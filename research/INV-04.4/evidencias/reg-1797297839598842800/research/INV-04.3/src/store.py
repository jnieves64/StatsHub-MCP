import base64, json, sqlite3
from pathlib import Path
from plan import canonical,sha
from errors import transient,delay

def connect(folder):
    db=sqlite3.connect(folder/'motor.sqlite')
    db.executescript((Path(__file__).resolve().parents[1]/'esquema.sql').read_text(encoding='utf8'))
    db.row_factory=sqlite3.Row
    return db

def checkpoint(db,job,state,key,now,action):
    db.execute('UPDATE jobs SET state=?,source=? WHERE id=?',(state,key,job))
    db.execute('INSERT INTO checkpoints VALUES(?,?,?)',(job,now,action))

def merge(db,key,records):
    actions=[]
    for entity,patch,base in records:
        prev=db.execute('SELECT * FROM current_records WHERE entity=?',(entity,)).fetchone()
        rev=prev['rev'] if prev else 0
        if base is not None and base!=rev:
            raise Conflict(entity)
        value=json.loads(prev['value']) if prev else {}
        value.update(patch)
        data=canonical(value)
        if prev and data==prev['value']:
            actions.append('same')
            continue
        db.execute('INSERT INTO versions VALUES(?,?,?,?,?)',(entity,rev+1,data,sha(data.encode()),key))
        actions.append('update' if rev else 'new')
    return actions

class Conflict(Exception):
    pass

def finish(db,archive,key,policy,project,hook):
    outcome=archive.load(key,'ready')
    raw=archive.load(key,'raw')
    now=outcome['time']
    error=outcome['error']
    model=outcome['model']
    with db:
        row=db.execute('SELECT a.job,a.seq,j.spec FROM attempts a JOIN jobs j ON j.id=a.job WHERE a.id=?',(key,)).fetchone()
        spec=json.loads(row['spec'])
        if raw:
            body=base64.b64decode(raw['body'])
            if sha(body)!=raw['sha'] or raw['id']!=key:
                raise ValueError('archive integrity')
            db.execute('INSERT INTO responses VALUES(?,?,?,?,?,?)',
                       (key,now,raw['status'],body,raw['sha'],canonical(model) if model is not None else None))
        actions=[]
        if not error:
            if not raw:
                raise ValueError('missing capture')
            db.execute('SAVEPOINT records')
            try:
                actions=merge(db,key,project(spec,model))
            except Conflict:
                db.execute('ROLLBACK TO records')
                error='conflict'
            db.execute('RELEASE records')
        retry=transient(error) and spec.get('read_only') is True and row['seq']<=policy.retries
        state='retry' if retry else ('failed' if error else 'done')
        due=now+delay(raw,row['seq'],now) if transient(error) else None
        db.execute('UPDATE attempts SET state=?,error=?,retry_at=? WHERE id=?',(state,error,due,key))
        if retry:
            db.execute("UPDATE jobs SET state='retry' WHERE id=?",(row['job'],))
        else:
            checkpoint(db,row['job'],state,key,now,error or canonical(actions))
        hook('transaction',row['job'])

def reuse(db,job,spec,now):
    if spec.get('read_only') is not True or spec.get('force') or spec.get('ttl',0)<=0:
        return False
    match=db.execute("""SELECT a.id FROM attempts a JOIN jobs j ON a.job=j.id
        JOIN responses r ON r.attempt=a.id WHERE j.fingerprint=? AND a.state='done'
        AND r.received>? AND r.received<=? ORDER BY r.received DESC,a.rowid DESC LIMIT 1""",
        (job['fingerprint'],now-spec['ttl'],now)).fetchone()
    if match:
        checkpoint(db,job['id'],'cached',match[0],now,'cached')
    return bool(match)

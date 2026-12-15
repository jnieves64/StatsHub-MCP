import json, uuid, base64
from plan import sha
from plan import schedule
from store import finish,reuse

def recover(db,archive,policy,project,hook,run,clock):
    for key,job in db.execute("""SELECT a.id,a.job FROM attempts a JOIN jobs j ON a.job=j.id
                               WHERE j.run=? AND a.state='dispatching'""",(run,)).fetchall():
        if archive.load(key,'ready'):
            finish(db,archive,key,policy,project,hook)
        else:
            with db:
                raw=archive.load(key,'raw')
                if raw:
                    body=base64.b64decode(raw['body'])
                    if sha(body)!=raw['sha'] or raw['id']!=key:
                        raise ValueError('archive integrity')
                    db.execute('INSERT INTO responses VALUES(?,?,?,?,?,NULL)',
                               (key,clock.now(),raw['status'],body,raw['sha']))
                db.execute("UPDATE attempts SET state='uncertain',error='unknown' WHERE id=?",(key,))
                db.execute("UPDATE jobs SET state='uncertain' WHERE id=?",(job,))

async def execute(db,archive,transport,clock,policy,run,specs,project=lambda s,m:(),hook=lambda *a:None):
    schedule(db,run,specs,policy,clock.now())
    recover(db,archive,policy,project,hook,run,clock)
    end=clock.now()+policy.deadline
    for job in db.execute("SELECT * FROM jobs WHERE run=? AND state IN ('pending','retry') ORDER BY pos",(run,)).fetchall():
        spec=json.loads(job['spec'])
        jid=job['id']
        with db:
            if job['state']=='pending' and reuse(db,job,spec,clock.now()):
                continue
        while True:
            prev=db.execute('SELECT seq,retry_at FROM attempts WHERE job=? ORDER BY seq DESC LIMIT 1',(jid,)).fetchone()
            cooldown=db.execute("SELECT max(retry_at) FROM attempts WHERE error='http_429'").fetchone()[0]
            due=max((prev and prev[1]) or 0,cooldown or 0)
            if due>=end:
                break
            if due>clock.now():
                await clock.sleep(due-clock.now())
            with db:
                db.execute('BEGIN IMMEDIATE')
                pending=db.execute("SELECT count(*) FROM jobs WHERE run=? AND state='pending' AND id!=?",(run,jid)).fetchone()[0]
                if clock.now()>=end or not policy.allows(db,clock.now(),bool(prev),pending):
                    break
                key=uuid.uuid4().hex
                db.execute("INSERT INTO attempts(id,job,seq,charged,state) VALUES(?,?,?,?,'dispatching')",
                           (key,jid,prev[0]+1 if prev else 1,clock.now()))
                db.execute("UPDATE jobs SET state='dispatching' WHERE id=?",(jid,))
            outcome=await transport.call(spec,key)
            hook('after_send',jid)
            archive.stage(key,dict(outcome,time=clock.now()))
            finish(db,archive,key,policy,project,hook)
            hook('confirmed',jid)
            if db.execute('SELECT state FROM jobs WHERE id=?',(jid,)).fetchone()[0]!='retry':
                break
    with db:
        states={r[0] for r in db.execute('SELECT state FROM jobs WHERE run=?',(run,))}
        state='paused' if states-{'done','cached','failed'} else ('errors' if 'failed' in states else 'complete')
        db.execute('UPDATE runs SET state=? WHERE id=?',(state,run))
    return state

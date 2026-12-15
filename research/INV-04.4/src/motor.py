import asyncio,json,time,os,uuid,errno,base64
from pathlib import Path
from plan import Policy,canonical,schedule,sha
from store import connect,finish,reuse
from archive import Archive,write
from timing import UTC,Budget
from pool import Lane

def event(db,clock,kind,info):
    db.execute('insert into events(stamp,kind,info) values(?,?,?)',(clock.now(),kind,canonical(info)))

def uncertain(db,key,why):
    db.execute("update jobs set state='uncertain' where id=(select job from attempts where id=?)",(key,))
    db.execute("update attempts set state='uncertain',error=? where id=?",(why,key))

def recover(db,arc,policy,project,clock):
    for k, in db.execute("select id from attempts where state='dispatching'").fetchall():
        paths=[arc.folder/(k+'.'+n+'.json') for n in ('ready','raw')]
        try:
            ready,raw=[p.read_bytes() for p in paths]
            expected=db.execute('select digest from staged where id=?',(k,)).fetchone()
            json.loads(ready)
            data=json.loads(raw)
            if sha(base64.b64decode(data['body']))!=data['sha'] or data['id']!=k:
                raise ValueError('body')
            if not expected or expected[0]!=sha(ready+raw):
                raise ValueError('manifest')
        except (ValueError,FileNotFoundError) as exc:
            q=arc.folder/'quarantine'
            q.mkdir(exist_ok=True)
            for p in paths:
                if p.exists():
                    p.replace(q/p.name)
            with db:
                uncertain(db,k,'quarantine')
                event(db,clock,'quarantine',[k,str(exc)])
        else:
            finish(db,arc,k,policy,project,lambda *a:None)
            with db:
                event(db,clock,'recovered',k)

async def run(folder,port,specs,cfg,project,clock=None,inject=None):
    clock=clock or UTC()
    start=time.perf_counter()
    db=connect(folder)
    arc=Archive(folder)
    policy=Policy(**cfg['policy'])
    schedule(db,'R',specs,policy,clock.now())
    b=Budget(db,cfg,clock)
    with db:
        event(db,clock,'pid',[os.getpid(),b.end])
    recover(db,arc,policy,project,clock)
    recovery=time.perf_counter()-start
    lanes=[Lane(port,arc,cfg['once']) for _ in range(cfg['width'])]
    limits=[json.loads(r[0]) for r in db.execute("select info from events where kind='limit'")]
    limit=min([policy.maximum]+limits)
    reasons={}
    observations=[]
    stopped=False
    try:
        while not stopped:
            jobs=list(db.execute('select * from jobs order by pos'))
            done={specs[j['pos']]['id'] for j in jobs if j['state'] in ('done','cached')}
            todo=[j for j in jobs if j['state'] in ('pending','retry')]
            if not todo:
                break
            todo.sort(key=lambda j:(not specs[j['pos']]['required'],-specs[j['pos']]['priority'],j['pos']))
            wave=[]
            cached=False
            reasons={}
            wait=0
            for j in todo:
                s=specs[j['pos']]
                if not set(s['deps'])<=done:
                    reasons[j['id']]='dependency'
                    continue
                with db:
                    if j['state']=='pending' and reuse(db,j,s,clock.now()):
                        cached=True
                        continue
                prev=db.execute('select seq,retry_at from attempts where job=? order by seq desc limit 1',(j['id'],)).fetchone()
                due=db.execute("select max(retry_at) from attempts where error='http_429'").fetchone()[0] or 0
                due=max(due,(prev and prev[1]) or 0)
                if due>clock.now():
                    wait=due if not wait else min(wait,due)
                    reasons[j['id']]='retry-after'
                    continue
                with db:
                    db.execute('begin immediate')
                    forecast=b.admission(s,policy,limit,prev is not None)
                    event(db,clock,'forecast',forecast)
                    if forecast['reason']:
                        reasons[j['id']]=forecast['reason']
                        continue
                    k=uuid.uuid4().hex
                    now=clock.now()
                    db.execute("insert into attempts(id,job,seq,charged,state) values(?,?,?,?,'dispatching')",
                               (k,j['id'],prev[0]+1 if prev else 1,now))
                    db.execute('insert into ledger values(?,?,?,NULL,?)',(k,s['cost'],s['group'],now))
                    db.execute("update jobs set state='dispatching' where id=?",(j['id'],))
                    b.checkpoint()
                    wave.append((k,s,time.perf_counter()+min(forecast['left'],cfg['timeout'])))
                if len(wave)==len(lanes):
                    break
            if not wave:
                if cached:
                    continue
                if wait and wait<min(b.stop,b.retry_limit) and wait>clock.now():
                    await asyncio.sleep(max(0,wait-clock.now()))
                    continue
                break
            results=await asyncio.gather(*(l.call(*item) for l,item in zip(lanes,wave)))
            for x in sorted(results,key=lambda r:r['end']):
                k=x['id']
                observations.append(x)
                t=time.perf_counter()
                if x.get('limit'):
                    limit=min(limit,int(x['limit']))
                    with db:
                        event(db,clock,'limit',limit)
                if x['error']=='http_404':
                    x['error']='session_lost'
                if x['error'] in ('unknown','unsent'):
                    with db:
                        uncertain(db,k,x['error'])
                else:
                    arc.stage(k,dict(error=x['error'],model=x['model'],time=clock.now()))
                    paths=[folder/(k+'.'+name+'.json') for name in ('ready','raw')]
                    with db:
                        db.execute('insert into staged values(?,?)',(k,sha(b''.join(p.read_bytes() for p in paths))))
                    if inject and inject('stage',db,k,paths,clock):
                        stopped=True
                        continue
                    try:
                        finish(db,arc,k,policy,project,lambda *a:inject and inject('transaction',db,k,paths,clock))
                    except OSError as exc:
                        if exc.errno!=errno.ENOSPC:
                            raise
                        with db:
                            event(db,clock,'enospc',k)
                        stopped=True
                x['persist_ms']=(time.perf_counter()-t)*1000+x.get('capture_ms',0)
                with db:
                    db.execute('update ledger set millis=? where id=?',((time.perf_counter()-x['start'])*1000,k))
                    b.checkpoint()
            if inject and inject('wave',db,None,None,clock):
                break
    finally:
        await asyncio.gather(*(l.stop() for l in lanes))
    with db:
        for j in db.execute("select * from jobs where state in ('pending','retry','dispatching')"):
            event(db,clock,'pending',[j['id'],reasons.get(j['id'],'interrupted')])
        states={r[0] for r in db.execute('select state from jobs')}
        state='complete' if states<={'done','cached'} else 'incomplete'
        db.execute('update runs set state=?',(state,))
        b.checkpoint()
        event(db,clock,'closed',dict(remaining=b.end-clock.now(),state=state))
    db.close()
    result=dict(ms=(time.perf_counter()-start)*1000,recovery_ms=recovery*1000,end=b.end,
        remaining=b.end-clock.now(),observations=observations,opens=sum(l.opens for l in lanes),limit=limit)
    write(folder/f'metrics-{time.time_ns()}.json',result)
    return result

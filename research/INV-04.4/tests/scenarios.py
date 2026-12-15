import sys,time,random,json,asyncio,os,errno
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from motor import run
from archive import write
from timing import UTC
from mock import start

groups='entidades historiales colectivos individuales alineaciones complementos'.split()

def inputs(n,count,width=1,once=False,seed=44):
    rng=random.Random(seed)
    total={35:4,36:5,47:12,41:6}.get(n,90)
    cfg=dict(total=total,extract=total-1,close=1,persist=.5,post=1,timeout=8,
             retry_until=total-2,width=width,once=once,seed=seed,
             policy=dict(maximum=count+3,window=count+3,seconds=10,retries=1))
    if n==36:
        cfg['timeout']=1.1
    if n==37:
        cfg['policy']['maximum']=2
    if n==41:
        cfg['policy'].update(maximum=4,window=2,seconds=10)
    if n==48:
        cfg['policy'].update(maximum=300,window=300)
    specs=[]
    for i in range(count):
        mode={31:'lost',32:'busy',36:'slow',42:'quota',50:'disconnect'}.get(n)
        ms=5
        size=128
        if n in (40,48):
            ms=120 if i%59==0 else min(55,int(rng.lognormvariate(1.2,1)))
            size=rng.choice([64,2048,16384])
        if n==43:
            ms=45
            size=2048
        if n==44:
            ms=[190,120,60,5][i%4]
        if n==36:
            ms=3000
        s=dict(id=str(i),provider='SYN',tool='sample',args=dict(i=i,ms=ms,mode=mode,size=size),
               deps=[],priority=0,required=i<int(.7*count+.99),cost=1,seconds=.04,
               due=time.time()+total,group=groups[i%6],read_only=True,ttl=0)
        if n==32 and i==1:
            s.update(args=specs[0]['args'],ttl=60,deps=['0'])
        if n==35:
            s['seconds']=2
        if n==37:
            s.update(required=i in (2,3),priority=100 if i<2 else 0)
        if n==38:
            s['deps']=[['1'],['2'],[],['missing']][i]
        if n==41 and i==3:
            s['seconds']=12
        if n==41 and i==4:
            s['cost']=4
        if n==49:
            s['args'].update(i=1,rev=[1,1,2][i])
        specs.append(s)
    return cfg,specs

def project(s,m):
    args=m['structuredContent']
    return [(str(args['i']),args,None)]

async def scenario(folder,n,phase='full'):
    cfg,specs=json.loads((folder/'plan.json').read_bytes())
    server=start(folder)
    clock=UTC()
    if n==47 and phase=='resume':
        clock=UTC(source=lambda:float((folder/'injected.txt').read_text()))
    def inject(step,db,k,paths,c):
        if n==45 and step=='stage':
            (folder/(k+'.witness')).write_bytes(paths[1].read_bytes())
            index=db.execute('select count(*) from staged').fetchone()[0]
            if index==1:
                paths[0].write_bytes(b'{')
            elif index==2:
                raw=json.loads(paths[1].read_bytes())
                raw['sha']='0'*64
                write(paths[1],raw)
            else:
                paths[1].write_bytes(paths[1].read_bytes()[:18])
            return True
        if n==46 and step=='transaction':
            raise OSError(errno.ENOSPC,'synthetic')
        if n==34 and step=='wave':
            return True
        if n==47 and step=='wave':
            end=db.execute('select end_utc from deadlines').fetchone()[0]
            (folder/'injected.txt').write_text(str(end-2.3))
            db.execute('update deadlines set last_utc=?',(end-2.3,))
            db.commit()
            os._exit(77)
    try:
        await run(folder,server.server_port,specs,cfg,project,clock,inject if phase!='resume' else None)
    finally:
        server.shutdown()
        server.server_close()
        write(folder/f'server-{phase}.json',dict(log=server.logs,peak=server.peak,active=len(server.sessions)))

if __name__=='__main__':
    asyncio.run(scenario(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3]))

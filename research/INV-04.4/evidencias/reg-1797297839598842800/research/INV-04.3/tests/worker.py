import sys,os,json,time,asyncio,threading
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from engine import execute
from store import connect
from archive import Archive,write
from plan import Policy,identity
from transport import LocalHTTP

class Fake:
    def __init__(self,t):
        self.t=t
    def now(self):
        return self.t
    async def sleep(self,n):
        self.t+=n

def project(spec,model):
    args=model['structuredContent']
    patch=args.get('patch',{'valor':args['id']}).copy()
    base=patch.pop('base',None)
    return [(spec['provider']+':'+str(args['id']),patch,base)]

def query(i=1,mode=None,patch=None,**options):
    args={'id':i,'mode':mode}
    if patch is not None:
        args['patch']=patch
    return dict(provider='SYN',tool='echo',args=args,context={'scope':'local'},read_only=True)|options

async def run(n,folder,port):
    folder.mkdir(exist_ok=True)
    db=connect(folder)
    arc=Archive(folder)
    transport=LocalHTTP(port,arc,0.45 if n==20 else 5)
    def hook(phase,jid):
        if (n,phase,jid) in [(22,'confirmed','batch:22'),(24,'transaction','batch:0'),(29,'after_send','batch:0')]:
            os._exit(77)
    async def batch(specs=None,name='batch',t=100,**opts):
        return await execute(db,arc,transport,Fake(t),Policy(**opts),name,specs or [query()],project,hook)
    fixture=json.loads((ROOT/'fixtures/casos.json').read_bytes())
    if n==14:
        a=query()
        b=query()
        b['args']=dict(reversed(list(b['args'].items())))
        ids=[identity(x) for x in (a,b,query(2),query(provider='other'),query(tool='other'),query(context={}))]
        assert ids[0]==ids[1] and len(set(ids))==5
        write(folder/'identities.json',ids)
        await batch([a,b|{'ttl':30}])
    elif n in (15,16):
        await batch([query(ttl=10)])
        await batch([query(ttl=10)],'second',105 if n==15 else 110)
        if n==16:
            await batch([query(ttl=10,force=True)],'forced',111)
    elif n==17:
        for t in [100,109,110]:
            await batch([query(i) for i in range(3)],t=t,window=2,seconds=10)
            assert db.execute('select count(*) from attempts').fetchone()[0]==(3 if t==110 else 2)
    elif n in (18,19):
        await batch([query(i) for i in range(4)],maximum=3,reserve=1)
    elif n==20:
        await batch([query(i,mode) for i,mode in enumerate(fixture['errores'])])
    elif n==21:
        await batch([query(1,429),query(2,503,read_only=False),query(3,503),query(4)],retries=2,maximum=7)
    elif n in (22,23):
        await batch([query(i) for i in range(30)])
    elif n==25:
        await batch(name='first' if not db.execute('select count(*) from runs').fetchone()[0] else 'second')
    elif n in (26,27):
        patches=fixture['versiones'] if n==26 else fixture['versiones'][:4]
        await batch([query(patch=x) for x in patches])
    elif n in (29,30):
        await batch([query(read_only=False)])
    elif n in (32,33):
        if n==32:
            def interrupt():
                while not (folder.parent/'accepted.flag').exists():
                    time.sleep(.01)
                os._exit(77)
            threading.Thread(target=interrupt,daemon=True).start()
        await batch([query(mode='unanswered',read_only=False)])
    else:
        await batch()
    db.close()

if __name__=='__main__':
    root=Path(sys.argv[1])
    for arg in sys.argv[3:]:
        n=int(arg)
        folder=root/str({19:18,23:22,30:29,31:24,33:32}.get(n,n))
        start=time.perf_counter()
        asyncio.run(run(n,folder,int(sys.argv[2])))
        write(folder/f'worker{n}-{os.getpid()}.json',dict(pid=os.getpid(),ms=(time.perf_counter()-start)*1000))

import sys,time,subprocess,json,asyncio,hashlib,os
from pathlib import Path
from scenarios import ROOT,inputs,scenario,write

def manifest():
    base=ROOT.parents[1]
    originals=[base/f for f in json.loads((ROOT.parent/'INV-04.1/resultados.json').read_bytes())['sha256']]
    for n in (1,2,3):
        originals.extend(p for p in (ROOT.parent/f'INV-04.{n}').rglob('*') if p.is_file())
    return {str(f.relative_to(base)):hashlib.sha256(f.read_bytes()).hexdigest() for f in originals}

def cases():
    for seed in (44,45):
        for n in (29,30):
            yield n,30,1,n==30,seed
        for width in (1,2,4):
            yield 43,60,width,False,seed
    for n,count,width in [(31,4,1),(32,2,1),(33,3,1),(34,4,1),(35,1,1),(36,1,1),
        (37,4,1),(38,4,1),(39,24,1),(40,120,2),(41,5,2),(42,4,1),(44,8,4),(45,3,3),
        (46,1,1),(47,6,2),(48,300,4),(49,3,1),(50,1,1)]:
        yield n,count,width,False,44

def child(f,n,phase,code=0):
    p=subprocess.Popen([sys.executable,'-B',str(ROOT/'tests/scenarios.py'),str(f),str(n),phase],
        stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    out=p.communicate(timeout=180)[0].decode(errors='replace')
    write(f/(phase+'.process.json'),dict(pid=p.pid,code=p.returncode,output=out))
    if p.returncode!=code:
        raise RuntimeError(out[-1500:])

def run():
    if not __debug__:
        raise ValueError('No -O')
    base=ROOT/'evidencias'/('run-'+str(time.time_ns()))
    base.mkdir()
    print(base,flush=True)
    before=manifest()
    write(base/'before.json',before)
    write(base/'cases.json',list(cases()))
    for n,count,width,once,seed in cases():
        f=base/f'{n}-{width}-{seed}'
        f.mkdir()
        write(f/'plan.json',inputs(n,count,width,once,seed))
        print(f.name,flush=True)
        t=time.perf_counter()
        if n in (34,45,46,47):
            child(f,n,'first',77 if n==47 else 0)
            child(f,n,'resume')
        elif n==48:
            child(f,n,'full')
        else:
            asyncio.run(scenario(f,n))
        write(f/'wall.json',dict(ms=1000*(time.perf_counter()-t)))
    subprocess.run([sys.executable,'-B',str(ROOT/'tests/next_window.py'),str(base)],check=True)
    subprocess.run([sys.executable,'-B',str(ROOT/'tests/profile_calls.py'),str(base)],check=True)
    after=manifest()
    write(base/'after.json',after)
    assert before==after
    subprocess.run([sys.executable,'-B',str(ROOT/'tests/report.py'),str(base)],check=True)

if __name__=='__main__':
    run()

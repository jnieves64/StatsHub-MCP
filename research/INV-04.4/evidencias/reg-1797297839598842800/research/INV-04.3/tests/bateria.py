import sys,os,subprocess,time,json,sqlite3,shutil,csv,base64
from datetime import datetime,timezone
from pathlib import Path
from contextlib import closing
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from plan import sha,canonical
from archive import write
from simulador import start
from audit import audit

def hashes():
    base=ROOT.parents[1]
    files=[base/k for k in json.loads((ROOT.parent/'INV-04.1/resultados.json').read_bytes())['sha256']]
    for name in ['INV-04.1','INV-04.2']:
        files.extend(p for p in (ROOT.parent/name).rglob('*') if p.is_file())
    return {str(p.relative_to(base)):sha(p.read_bytes()) for p in files}

def test():
    before=hashes()
    folder=ROOT/'evidencias'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    folder.mkdir()
    write(folder/'before.json',before)
    server=start(folder)
    def worker(*numbers,crash=False):
        t=time.perf_counter()
        p=subprocess.Popen([sys.executable,'-B',str(ROOT/'tests/worker.py'),str(folder),str(server.server_port),*map(str,numbers)],
                           stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        output=p.communicate(timeout=90)[0]
        elapsed=(time.perf_counter()-t)*1000
        write(folder/f'process-{p.pid}.json',dict(pid=p.pid,tests=numbers,ms=elapsed,code=p.returncode,output=output.decode(errors='replace')))
        if p.returncode!=(77 if crash else 0):
            raise RuntimeError(output[-2000:])
        return elapsed
    results=[]
    print(folder,flush=True)
    try:
        worker(*range(13,19),20,21,26,27)
        for n in [*range(13,30),32]:
            initial=None
            if n in (19,23,28):
                ms=worker(n)
            elif n==22:
                ms=worker(22,crash=True)
            elif n==25:
                ms=worker(25)+worker(25)
            elif n in (24,29,32):
                ms=worker(n,crash=True)
                with closing(sqlite3.connect(folder/str(n)/'motor.sqlite')) as db:
                    initial=[db.execute('pragma integrity_check').fetchone()[0],
                             db.execute('select state from attempts').fetchone()[0]]
                    initial.extend(db.execute('select count(*) from '+t).fetchone()[0] for t in ('responses','versions','checkpoints'))
                    assert initial==['ok','dispatching',0,0,0]
                ms+=worker({24:31,29:30,32:33}[n])
            else:
                ms=json.loads(next((folder/str(n)).glob('worker*.json')).read_bytes())['ms']
            results.append(audit(folder,n,ms,initial))
            print(n,results[-1]['estado'],flush=True)
        ids=[json.loads(line)['id'] for line in (folder/'server.jsonl').read_bytes().splitlines()]
        assert len(ids)==len(set(ids))==sum(r['enviadas'] for r in results)
    finally:
        server.shutdown()
        server.server_close()
    regression=folder/'regresion'/'INV-04.2'
    (regression/'scripts').mkdir(parents=True)
    (regression.parent/'INV-04.1').mkdir()
    shutil.copyfile(ROOT.parent/'INV-04.1/resultados.json',regression.parent/'INV-04.1/resultados.json')
    script=regression/'scripts/banco.py'
    original=(ROOT.parent/'INV-04.2/scripts/banco.py').read_text(encoding='utf8')
    script.write_text(original.replace('ROOT.parents[1]/k','ROOT.parents[5]/k'),encoding='utf8')
    subprocess.run([sys.executable,'-B',str(script)],check=True)
    reg=json.loads((regression/'resultados.json').read_bytes())
    assert len(reg['pruebas'])==12 and all(r['estado']=='APROBADA' for r in reg['pruebas'])
    assert json.loads((regression/'fixtures/casos.json').read_bytes())==json.loads((ROOT.parent/'INV-04.2/fixtures/casos.json').read_bytes())
    after=hashes()
    write(folder/'after.json',after)
    assert before==after
    report=dict(fecha_utc=folder.name,archivos=len(after),pruebas=results,regresion=reg['resumen'],lector=os.getpid())
    write(folder/'resultados.json',report)
    write(ROOT/'resultados.json',report)
    with (ROOT/'matriz_pruebas.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=results[0])
        w.writeheader()
        w.writerows(results)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('No usar -O')
    test()

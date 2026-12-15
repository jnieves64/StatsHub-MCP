from plan import oldhash
from base import *
import uuid,shutil,subprocess
def regression():
    manifest=read(OLD/'manifest.json')
    folder=ROOT/('copia_'+uuid.uuid4().hex)
    folder.mkdir()
    try:
        tmp=Path(folder)
        files=['registro.py','motor.py','fixtures.py','pruebas.py','nombres.txt']
        for name in files:
            assert sha((OLD/name).read_bytes())==manifest[name]
            shutil.copyfile(OLD/name,tmp/name)
        shutil.copyfile('local.py',tmp/'local.py')
        content=[]
        meta=[]
        for label in 'AB':
            (tmp/label).mkdir()
            subprocess.run([sys.executable,'-I','-B','local.py','pruebas.py',label],cwd=tmp,check=True)
            content.append(read(tmp/label/'contenido.json'))
            meta.append(read(tmp/label/'meta.json'))
        results=content[0]['casos'].copy()
        hashes=[sha(canon(c).encode()) for c in content]
        previous=read(OLD/'resultados.json')['subcasos']
        assert len(results)==202 and len(previous)==205
        for original,got in zip(previous[-3:],[meta[0]['pid']!=meta[1]['pid'],content[0]==content[1],hashes[1]]):
            results.append(original|dict(obtenido=got,resultado='PASS' if got==original['esperado'] else 'FAIL'))
        ok=hashes==[oldhash]*2 and canon(results)==canon(previous) and all(x['resultado']=='PASS' for x in results)
        save('regresion.json',dict(archivos={n:manifest[n] for n in files},hashes=hashes,meta=meta,subcasos=results,conforme=ok))
        return ok
    finally:
        if folder.parent==ROOT and not folder.is_symlink(): shutil.rmtree(folder)
if __name__=='__main__': print(regression())



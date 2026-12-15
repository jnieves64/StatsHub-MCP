import sys,subprocess,json,shutil,time
from pathlib import Path
root=Path(__file__).resolve().parents[1]
dest=root/'evidencias'/('reg-'+str(time.time_ns()))
base=root.parents[1]
files=list(json.loads((root.parent/'INV-04.1/resultados.json').read_bytes())['sha256'])
files+=['research/INV-04.1/resultados.json','research/INV-04.2/scripts/banco.py','research/INV-04.2/fixtures/casos.json','research/INV-04.3/esquema.sql']
for name in ['src','tests','fixtures']:
    files.extend(p.relative_to(base) for p in (root.parent/'INV-04.3'/name).glob('*') if p.is_file())
for f in files:
    (dest/f).parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(base/f,dest/f)
exp=dest/'research/INV-04.3'
(exp/'evidencias').mkdir()
subprocess.run([sys.executable,'-B',str(exp/'tests/bateria.py')],cwd=dest,check=True)
r=json.loads((exp/'resultados.json').read_bytes())
assert len(r['pruebas'])==18 and all(p['estado']=='APROBADA' for p in r['pruebas'])
assert r['regresion']['estado']=='APROBADA'
(root/'evidencias/regression.json').write_text(json.dumps(dict(folder=dest.name,previas=18,banco=12,detalle=r['regresion'])),encoding='utf8')

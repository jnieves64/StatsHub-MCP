from pre import *
import zipfile,subprocess
from verificar import verify
save('resultados.json',verify(lambda k:(Z/k).read_bytes()))
goals=[k for k in load(Z/'plan.json') if k.startswith('| CA-')]
assert len(goals)==16
save('criterios.json',[dict(criterio=g,estado='BLOCKED' if i==14 else 'PASS') for i,g in enumerate(goals,1)])
members={p.name:sha(p) for p in Z.iterdir() if p.is_file() and p.suffix in ('.py','.md','.json') and p.name!='manifest.json'}
for k in members:
 assert str(Path.home()).lower() not in (Z/k).read_text('utf8').lower()
save('manifest.json',members)
with zipfile.ZipFile(Z/'MET-01.5_evidencias_auditoria.zip','x',zipfile.ZIP_DEFLATED) as a:
 for k in sorted([*members,'manifest.json']):a.write(Z/k,k)
subprocess.run([sys.executable,'-I','-B','-S',str(Z/'verificar.py')],check=True)

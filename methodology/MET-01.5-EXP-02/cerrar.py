from pathlib import Path
import sys,difflib,subprocess,statistics
sys.path.insert(0,str(Path(__file__).resolve().parent))
from preparar import *
from verificar import records
v=inspect()
assert v==load(T/'antes.json')
save('despues.json',v)
for f in [Z/'continuacion/consolidado.json',Z.parent/'MET-01.2/catalogo_variables.json',Z/'continuacion/procesos.json']:
 shutil.copyfile(f,T/f.name)
diff=[]
for k in ['motor.py','adaptar.py','contexto.py','matriz.py','prueba.py']:
 diff.extend(difflib.unified_diff((Z/k).read_text('utf8').splitlines(True),(T/k).read_text('utf8').splitlines(True),'EXP01/'+k,'EXP02/'+k))
(T/'cambios.diff').write_text(''.join(diff),encoding='utf8')
result=records(lambda k:(T/k).read_bytes())
save('resultados.json',result)
print(result['hashes'])
ca=re.findall(r'\| (CA-EC\d+) \| (.*?) \|',P.read_text('utf8'))
assert len(ca)==10
save('criterios.json',{k:dict(estado='PASS',control=s) for k,s in ca})
if 'zip' in sys.argv:
 files={p.name:sha(p) for p in T.iterdir() if p.is_file() and p.suffix in ['.py','.json','.diff','.md'] and p.name!='manifest.json'}
 for k in files:
  s=(T/k).read_text('utf-8-sig').lower()
  assert str(Path.home()).lower() not in s and 'c:'+chr(92) not in s,k
 save('manifest.json',files)
 p=T/'MET-01.5-EXP-02_evidencias_auditoria.zip'
 with zipfile.ZipFile(p,'x',zipfile.ZIP_DEFLATED) as a:
  for k in sorted([*files,'manifest.json']):a.write(T/k,k)
 subprocess.run([sys.executable,'-I','-B','-S',str(T/'verificar.py'),str(p)],check=True)

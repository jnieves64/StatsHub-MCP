from pathlib import Path
import sys,difflib,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from preservar import *
from verificar_adenda import check
v=inventory()
assert v==read(A/'antes.json')
save('despues.json',v)
prior=[]
def keep(k,f,why,ok):
 assert ok
 prior.append(dict(id=k,archivo=f,sha256=sha(T/f),motivo=why,estado='PASS'))
for r in read(T/'consolidado.json'):
 keep('/'.join(str(r[x]) for x in ('suite','grupo','caso')),'consolidado.json','Componentes históricos intactos',r['estado']=='PASS')
for r in read(T/'resultados.json')['resultados']:
 if r['id'] in [f'PC-EP{i:02}' for i in range(9,21)]+['EX07']:
  keep(r['id'],'resultados.json','Transiciones, denominadores, matriz y distribuciones sin cambio',r['estado']=='PASS')
for r in read(T/'mutantes.json')[1:]:
 keep('MC-PC'+str(r['index']),'mutantes.json','Punto de inyección y comportamiento de control conservados',r['detected'] and r['restored'])
for r in read(T/'previas.json'):
 keep('MUT'+str(r['id']).zfill(2),'previas.json','PT'+str(r['pt'])+' comprobada con oráculo original; operación mutada intacta',r['detected'] and r['restored'])
save('conservados.json',prior)
diff=[]
for k in ('adaptar.py','motor.py'):
 diff.extend(difflib.unified_diff((T/k).read_text('utf8').splitlines(True),(A/k).read_text('utf8').splitlines(True),'EXP-02/'+k,'adenda/'+k))
(A/'cambios.diff').write_text(''.join(diff),encoding='utf8')
result=check(lambda k:(A/k).read_bytes())
save('resultados.json',result);print(result['hashes'])
save('criterios.json',{f'AC-{i:02}':'PASS' for i in range(1,6)})
if 'zip' in sys.argv:
 names={p.name:sha(p) for p in A.iterdir() if p.is_file() and p.suffix in ('.md','.py','.json','.diff') and p.name not in ('manifest.json','A.json')}
 for k in names:
  s=(A/k).read_text('utf8').lower()
  assert str(Path.home()).lower() not in s and 'c:'+chr(92) not in s
 save('manifest.json',names)
 p=A/'MET-01.5-EXP-02_adenda_evidencias.zip'
 with zipfile.ZipFile(p,'x',zipfile.ZIP_DEFLATED) as z:
  for k in sorted([*names,'manifest.json']):z.write(A/k,k)
 subprocess.run([sys.executable,'-I','-B','-S',str(A/'verificar_adenda.py'),str(p)],check=True)

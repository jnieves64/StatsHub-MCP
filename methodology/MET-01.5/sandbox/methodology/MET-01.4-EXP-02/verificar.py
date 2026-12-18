"""Verificación autónoma del paquete. No importa el motor ni sus pruebas."""
from pathlib import Path
import csv,hashlib,json,zipfile,statistics,math
from fractions import Fraction as F
from collections import Counter
D=Path(__file__).resolve().parent
def meta(b):return dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(n):
 with (D/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def data(n):return json.loads((D/n).read_bytes())
def tests():
 assert __debug__
 expected=data('oraculos_PC.json')
 for n,h in data('sello.json').items():
  if n not in ('ensayo.py','mutar.py','motor4.py','api4.py'):assert meta((D/n).read_bytes())['sha256']==h
  else:assert data('antes.json')['MET-01.4/'+n]==h
 tests=read('PC.csv');mut=read('MC.csv')
 assert len(tests)==len(expected['PC'])==20 and len(mut)==5
 for j,row in enumerate(tests,1):
  assert row['id']==f'PC-M{j:02}' and row['estado']=='PASS'
  assert row['esperado']==row['obtenido'] and json.loads(row['obtenido'])==expected['PC'][j-1]
 for j,row in enumerate(mut,1):
  target=tests[expected['MC'][j-1]-1]
  assert row['id']==f'MC-M{j:02}' and row['prueba']==target['id']
  assert row['control']==target['obtenido'] and row['obtenido']!=row['control'] and row['estado']=='PASS'
  code=(D/'motor4.py').read_bytes().decode('utf8')
  assert code.count(row['previo'])==1 and meta(code.replace(row['previo'],row['cambio']).encode())['sha256']==row['sha256']
 examples=data('ejemplos.json')
 assert [x['axis']['rachas'][0] for x in examples[:2]]==[1,2]
 assert len({x['config_id'] for x in examples})==5
 for sample in examples:
  assert meta(json.dumps(sample['config'],sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())['sha256']==sample['config_id']
 for sample,distances in zip(examples[2:],[[4,0],[1,0],[5,1]],strict=True):
  w=[F(1,2**i) for i in distances]
  assert sample['config']['recencia']['distancias']==distances and list(map(F,sample['weights']['raw']))==w
  assert F(sample['weights']['mean'])==(w[0]+5*w[1])/sum(w)
  assert F(sample['weights']['ess'])==sum(w)**2/sum(i*i for i in w)
 assert list(map(F,json.loads(tests[12]['obtenido'])))==[F(-1,2),F(2)]
 ca,cb=[data('correctivo_'+k+'.json') for k in 'AB']
 assert ca['sha256']==cb['sha256'] and ca['pid']!=cb['pid']
 assert ca['adicional']['ultima_invalida']==[[4],[1]]
 assert [r['racha'] for r in read('contraste_temporal.csv')]==['2','1','2']
 assert len(data('fixtures.json')['FM'])==12
 old=data('oraculos.json')
 for label in ['original','corregido']:
  a,b=data(label+'_procesos.json')
  assert a['hash']==b['hash'] and a['pid']!=b['pid']
  if label=='original':assert a['hash']=='74922a3dcbbac54c55dd12008e17ec9adc5c96fa3fdf4e970e31abe4c629ea20'
  for name,n in [('PT',40),('EX',10),('MUT',15)]:
   cases=read(label+'_'+name+'.csv')
   assert len(cases)==n
   for j,r in enumerate(cases):
    assert r['id']==f'{name}-M{j+1:02}' and r['estado']=='PASS'
    if name=='MUT':
     k=old['MUT'][j]
     assert r['prueba']==f'PT-M{k:02}' and r['obtenido']!=r['base'] and json.loads(r['base'])==old['PT'][k-1]
    else:assert r['esperado']==r['obtenido'] and json.loads(r['obtenido'])==old[name][j]
 hist=read('regresiones.csv')
 assert len(hist)==len({(r['suite'],r['grupo'],r['caso']) for r in hist})==652
 assert all(r['estado']=='PASS' for r in hist)
 for suite,n,h in [('MET-01.2',205,'548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d'),('MET-01.3',260,'9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87'),('MET-01.3-EXP-02',187,'52e12915db7189d57d55b60d3dd329a67689af5f880d5cd0f7be9e429283c161')]:
  assert sum(r['suite']==suite and r['hash']==h for r in hist)==n
 cells=read('aplicabilidad.csv');lookup={(r['variable'],r['elemento']):r['estado'] for r in cells}
 assert len(cells)==len(lookup)==4288 and len({k for k,v in lookup})==64 and len({v for k,v in lookup})==67
 assert all(r['razon'] and r['estado'] in ['APPLICABLE','CONDITIONAL','NOT_APPLICABLE'] for r in cells)
 assert {(r['variable'],r['elemento']) for r in read('cambios_matriz.csv')}=={('DIS-07','MP-06.02'),('TER-02','MP-06.02')}
 op=read('contraste_DC.csv');func=read('funcional.csv')
 assert len(func)==len({(v['variable'],v['unidad']) for v in func})==172
 assert len(op)==len({(r['variable'],r['unidad'],r['elemento'],r['variante']) for r in op})==2064
 for r in op:
  assert lookup[r['variable'],r['elemento']]==r['matriz']
  if r['observado']=='VALID':assert r['matriz']!='NOT_APPLICABLE'
 for v in func:
  assert v['seleccion']=='4' and v['validos']=='2' and v['perfil']=='VALID'
  assert (v['pesos']=='VALID')==(v['dominio'] not in ('categoría','instante'))
  assert (v['r90']=='VALID')==(v['dominio']=='conteo' and v['unidad']=='jugador-encuentro')
 rc=read('rendimiento.csv')
 assert len(rc)==6 and len(set(r['hash_comparable'] for r in rc))==1
 for k in ['original','corregido']:
  times=[float(r['segundos']) for r in rc if r['version']==k]
  assert len(times)==3 and all(math.isfinite(t) and t>0 for t in times)
  assert all(float(r['mediana'])==statistics.median(times) and r['muestras']=='500' for r in rc if r['version']==k)
 assert data('antes.json')==data('despues.json')
def package():
 m=data('manifest.json')
 assert all(meta((D/n).read_bytes())==h for n,h in m.items())
 p=D/'MET-01.4-EXP-02_evidencias_auditoria.zip'
 if p.exists():
  with zipfile.ZipFile(p) as z:
   assert z.testzip() is None and sorted(z.namelist())==sorted([*m,'manifest.json'])
   assert all(z.read(n)==(D/n).read_bytes() for n in z.namelist())
if __name__=='__main__':
 tests()
 assert [(r['id'],r['estado']) for r in read('criterios.csv')]==[(f'CA-C{i:02}','PASS') for i in range(1,11)]
 package()
 print('PASS')

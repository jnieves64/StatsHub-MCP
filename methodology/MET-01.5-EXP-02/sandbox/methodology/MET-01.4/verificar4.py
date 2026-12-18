"""Verificación sobre matrices y contenidos. No importa el motor."""
import sys,csv,hashlib,json,math,statistics,zipfile
from pathlib import Path
from fractions import Fraction as F
X=Path(__file__).resolve().parent
def load(n):return json.loads((X/n).read_bytes())
def read(n):
 with (X/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(obj):return json.dumps(obj,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def verify(final=True):
 assert __debug__
 for name,h in load('congelado.json').items():assert sha((X/name).read_bytes())==h
 exp=load('oraculos.json')
 for group,n in [('PT',40),('EX',10)]:
  data=read('resultados_'+group+'.csv')
  assert len(data)==n
  for i,r in enumerate(data):
   assert r['id']==f'{group}-M{i+1:02}' and r['estado']=='PASS'
   assert canonical(exp[group][i])==r['esperado'].encode()==r['obtenido'].encode()
 muts=read('resultados_MUT.csv')
 assert len(muts)==15
 for i,m in enumerate(muts):
  k=exp['MUT'][i]
  assert m['id']==f'MUT-M{i+1:02}' and m['prueba']==f'PT-M{k:02}'
  assert canonical(exp['PT'][k-1])==m['base'].encode()!=m['obtenido'].encode()
  assert m['original']!=m['cambio'] and m['estado']=='PASS'
 a,b=[load('proceso_'+k+'.json') for k in 'AB']
 assert a['pid']!=b['pid'] and a['hash']==b['hash']
 for s in load('muestras_ejemplo.json'):
  sid=s.pop('sample_id')
  assert sha(canonical(s))==sid and sha(canonical(s['config']))==s['config_id']
  R,D,E,Xs,Q,V,I,S,VS=[set(s['sets'][k]) for k in 'R D E X Q V I S VS'.split()]
  assert D<=R and E|Xs|Q==D and len(E)+len(Xs)+len(Q)==len(D)
  assert V|I==E and not V&I and S<=E and VS==S&V
  assert set(s['selected'])==S
  w=s['weights']
  if VS:
   z=list(map(F,w['raw']))
   assert sum(z)>0 and F(w['ess'])==sum(z)**2/sum(t*t for t in z)
   assert F(w['mean'])==sum(p*s['selected'][k]['value'] for p,k in zip(z,s['sets']['VS']))/sum(z)
  for item in s['coverage']:
   if item['estado']=='VALID':assert 0<=F(item['valor'])==F(item['num'],item['den'])<=1
 profiles=load('integracion.json')
 assert len(profiles)==6
 for j,p in enumerate(profiles):
  assert p['profile_id']==['CORE','FULL','CUSTOM'][j%3] and len(p['seleccion'])==[27,82,11][j%3]
  assert p['estado']=='VALID' and p['cobertura']['conteos'][:4]==[5]+[4 if j<3 else 5]*3
  assert F(p['procedimientos']['ED-02.01']['valor'])==3
 assert len(load('suplemento.json')['contratos'])==172
 for v in load('suplemento.json')['casos']:assert canonical(v['esperado'])==canonical(v['obtenido'])
 reg=read('regresiones.csv')
 assert len(reg)==len({(r['suite'],r['grupo'],r['caso']) for r in reg})==652
 for suite,n,h in zip(('MET-01.2','MET-01.3','MET-01.3-EXP-02'),(205,260,187),('548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d','9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87','52e12915db7189d57d55b60d3dd329a67689af5f880d5cd0f7be9e429283c161')):
  rr=[r for r in reg if r['suite']==suite]
  assert len(rr)==n and all(r['estado']=='PASS' and r['hash']==h for r in rr)
  src=X.parent/suite/'resultados.json'
  if src.exists():
   old=json.loads(src.read_bytes())
   for row,actual in zip(old.get('casos',old.get('subcasos')),rr,strict=True):
    assert row.get('grupo',row.get('prueba'))==actual['grupo'] and str(row.get('caso',row.get('subcaso')))==actual['caso']
    for k in ['esperado','obtenido']:assert canonical(row[k])==canonical(json.loads(actual[k]))
 mp,ps=read('inventario_MP.csv'),read('principios_PS.csv')
 assert len(mp)==67 and len(ps)==20 and read('trazabilidad.csv')==mp+ps
 cells=read('aplicabilidad.csv')
 assert len(cells)==len({(r['elemento'],r['variable']) for r in cells})==4288
 assert len({r['variable'] for r in cells})==64 and set(r['elemento'] for r in cells)==set(r['id'] for r in mp)
 assert all(r['razon'] and r['control'] and r['estado'] in ('CONDITIONAL','APPLICABLE','NOT_APPLICABLE') for r in cells)
 extended=load('contraste_ventanas.json')
 assert len(extended)==375
 for exp,r in zip(load('contraste_oraculo.json'),extended,strict=True):
  assert exp==[r['estados'],r['ventana'],*r['conjuntos'],r['IC07']] and r['n_perfil']==len(exp[5])
 if not final:return
 t=read('benchmark_tiempo.csv');m=read('benchmark_memoria.csv')
 assert len(t)==36 and len(m)==12
 for j,(n,l,k) in enumerate([(100,50,4),(500,100,6),(2000,100,8),(5000,200,10)],1):
  for name in ('constructor','CORE','FULL'):
   a=[r for r in t+m if int(r['escenario'])==j and r['modo']==name]
   assert [r['repeticion'] for r in a]==['1','2','3','0']
   assert len(set(r['sha256'] for r in a))==1
   for r in a:
    assert [int(r[q]) for q in ['entidades','universo','observaciones','muestras','apariciones','perfiles']]==[n,l,n*l,n*k,n*sum(range(3,3+k)),0 if name=='constructor' else n*k]
   times=[float(r['segundos']) for r in a[:3]]
   assert all(math.isfinite(i) and i>0 for i in times)
   assert all(float(r['mediana'])==statistics.median(times) for r in a[:3]) and int(a[-1]['pico_python_bytes'])>0
 assert load('antes.json')==load('despues.json')
def package():
 m=load('manifest.json')
 for n,r in m.items():
  b=(X/n).read_bytes()
  assert r==dict(bytes=len(b),sha256=sha(b))
 zipname=X/'MET-01.4_evidencias_auditoria.zip'
 if zipname.exists():
  with zipfile.ZipFile(zipname) as z:
   assert z.testzip() is None and sorted(z.namelist())==sorted([*m,'manifest.json'])
   assert all(z.read(n)==(X/n).read_bytes() for n in z.namelist())
if __name__=='__main__':
 verify('previo' not in sys.argv)
 if 'previo' not in sys.argv:
  assert [v['estado'] for v in read('criterios_CA.csv')]==['PASS']*24
  package()
 print('Verificación satisfactoria')

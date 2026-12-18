"""Comprobación de registros sin carga del motor."""
from pre import *
from oraculo import expected
from fractions import Fraction as F
from math import isclose
from datetime import datetime,timezone
def same(a,b,approx=False):
 if type(b)==list:return type(a)==list and len(a)==len(b) and all(same(x,y,approx) for x,y in zip(a,b))
 if type(a)==bool or type(b)==bool:return type(a)==type(b) and a==b
 if a==None or b==None:return a==b
 try:
  x,y=F(a),F(b)
  return isclose(x,y,rel_tol=1e-8,abs_tol=1e-9) if approx and type(a)==float else x==y
 except (ValueError,TypeError):return a==b
def verify(z):
 members,manifest,missing=scan(z)
 def obj(k):return json.loads(members[k+'.json'])
 def tab(k):return list(csv.DictReader(io.StringIO(members[k+'.csv'].decode())))
 files,info=inputs()
 data=obj('entradas')
 assert data['inputs']==info['inputs'] and data['local02']==info['local02']
 for k,h in data['deps'].items():
  path=W/k
  if path.name=='base4.py':
   assert sha(path.read_bytes())==data['bootstrap']
   path=path.with_suffix('.original')
  assert sha(path.read_bytes())==h
 assert obj('antes')==obj('despues')==inventory()
 for k,h in obj('sello_oraculos').items():assert sha(members[k])==h
 exp=expected();f=obj('expectativas');cases=obj('resultados')
 assert len(f)==len(obj('fixtures')['casos'])==70 and len(cases)==len(exp)==50
 assert set(cases)==set(exp)==set(obj('A')['results'])
 for k,v in exp.items():
  r=cases[k]
  assert r['esperado']==v==f[k] and r['obtenido']==obj('A')['results'][k] and r['estado']=='PASS'
  assert same(r['obtenido'],v,k in ('FC-15','PT-MC08','PT-MC10','PT-MC11')),k
 fits=obj('A')['trace']['fits']
 assert len(fits)==7
 for fit in fits:
  r=fit['result']
  if isinstance(r,dict):assert r['converged'] and r['iterations']<=200 and 0<=r['gradient']<=1e-8
 proc=obj('procesos')
 assert len(proc)==2 and len(set(r['pid'] for r in proc))==2
 assert members['A.json']==members['B.json']
 for i,r in zip('AB',proc):assert sha(members[i+'.json'])==r['hash'] and obj(i+'_pid')==r['pid']
 cat=json.loads(files[2]['variables.json'])
 grid=tab('aplicabilidad')
 assert len(grid)==384 and {(r['variable'],r['modelo']) for r in grid}=={(c['id'],f'CM-{j:02}') for c in cat for j in range(1,7)}
 by={v['id']:v for v in cat}
 for r in grid:
  c=by[r['variable']]
  status='NOT_APPLICABLE' if 'equipo-encuentro' not in c['observacion'] or c['naturaleza']=='proporción' and r['modelo']=='CM-03' else 'APPLICABLE' if c['naturaleza']=='conteo' and r['modelo']=='CM-01' else 'CONDITIONAL'
  assert r['estado']==status and r['motivo'] and r['condiciones'] and c['naturaleza']==r['naturaleza']
 assert len({r['id'] for r in tab('trazabilidad')})==118
 assert members['regresiones_conservadas.json']==files[4]['consolidado.json']
 rg=tab('integracion')
 assert len(rg)==8 and {r['id'] for r in rg}=={k for k in cases if k.startswith('RG-')}
 for r in rg:assert json.loads(r['obtenido'])==cases[r['id']]['obtenido'] and r['estado']=='PASS'
 mut=tab('mutaciones')
 assert len(mut)==8
 for i,r in enumerate(mut,1):
  k=r['detector']
  assert k==obj('fixtures')['detectors'][i-1] and r['id']==f'MUT-MC{i:02}' and r['estado']=='PASS'
  assert json.loads(r['base'])==cases[k]['obtenido'] and json.loads(r['esperado'])==exp[k]
  assert not same(json.loads(r['mutante']),exp[k]) and r['diff']
 rc=tab('rendimiento')
 assert len(rc)==6 and {(int(r['targets']),int(r['per_signal']),int(r['rep'])) for r in rc}=={(n,l,i) for n,l in [(20,10),(100,30)] for i in (1,2,3)}
 for n in ('20','100'):
  rr=[r for r in rc if r['targets']==n]
  assert len({r['hash'] for r in rr})==1 and all(0<float(r['seconds'])<float('inf') and int(r['profiles'])==3*int(n) for r in rr)
 ca=tab('criterios')
 assert len(ca)==12
 for j,r in enumerate(ca,1):
  assert r['id']==f'CA-MC{j:02}' and r['estado']==('PENDIENTE_ACTA' if j==12 else 'PASS') and r['requisito']==f[r['id']]
 return dict(crc=True,manifest=sha(members['manifest.json']),members=len(members),inventario=len(obj('antes')['files']),casos=len(cases),historicas=722,matriz=384,mutantes=8,rg=8,mediciones=6,procesos=2,excepcion='MET-01.2 24/31 incluidos, siete originales cotejados por separado')
if __name__=='__main__':
 assert __debug__
 p=W/'MET-01.6_evidencias_auditoria.zip'
 act=W/'acta_CA-MC12.json'
 h=sha(p.read_bytes())
 if act.exists():assert get(act.name)['sha256']==h and get(act.name)['bytes']==p.stat().st_size
 with zipfile.ZipFile(p) as z:checks=verify(z)
 rec=dict(archivo=p.name,bytes=p.stat().st_size,sha256=h,checks=checks,estado='PASS',criterio='CA-MC12',utc=datetime.now(timezone.utc).isoformat())
 if not act.exists():
  with act.open('x',encoding='utf8') as stream:stream.write(dump(rec))
 else:assert get(act.name)['checks']==checks
 print(dump(rec))

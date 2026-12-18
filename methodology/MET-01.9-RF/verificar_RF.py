from pathlib import Path
from fractions import Fraction as F
import hashlib,json,csv,sys,zipfile
from comparar import check
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def uid(v):return sha(json.dumps(v,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False).encode())
def check_id(v):return v['materialization_id']==uid({k:x for k,x in v.items() if k!='materialization_id'})
def verify():
 for n in ('sello.json','sello_impacto.json','sello_limites.json','sello_RF.json','sello_frontera.json'):
  for k,v in read(n).items():assert sha((W/k).read_bytes())==v,k
 original=read('fuentes_RF.json')['manifest']
 for k,v in original.items():
  if k.startswith('demo/') and k!='demo/contexto_tactico.py':assert sha((W/k).read_bytes())==v,k
  if k in ('casos.json','casos_impacto.json','casos_limites.json','aplicabilidad.csv','comparar.py','antecedentes.json'):assert sha((W/k).read_bytes())==v,k
 a=read('proceso_A.json');assert a==read('proceso_B.json')
 groups={'rf':read('casos_RF.json')|read('casos_frontera.json'),'regression':read('casos.json')|read('casos_impacto.json')|read('casos_limites.json')}
 baseline=read('baseline.json')
 for g,cases in groups.items():
  assert set(cases)==set(a[g])
  for k,c in cases.items():
   r=a[g][k]['result'];assert not check(c,r),k
   if k.startswith('RF-CT'):assert baseline[k]['errors']
 assert len(groups['rf'])==46 and len(groups['regression'])==76
 for k in ('RF-CT02.1','boundary.base_candidate_abstain'):
  path='context' if k=='RF-CT02.1' else 'base'
  r=a['rf'][k]['result']['probability'][path]
  raw=r['MP_original']
  assert raw['decision']=='EMIT' and r['decision']=='ABSTAIN' and check_id(raw) and check_id(r)
  assert raw['materialization_id']==r['MP_materialization_id']
  assert all(x['decision']=='ABSTAIN' for x in r['queries'])
  assert [x['value'] for x in raw['queries']]==[x['value'] for x in r['queries']]
 d=a['rf']['RF-CT02.3']['result']['profiles'][0]['descriptors']['T01']
 assert F(d['value'])==F(1,2) and F(d['mass'])==1 and F(d['ess'])==1
 assert len(d['inactive'])==1 and F(d['inactive'][0]['weight'])==0 and d['inactive'][0]['numerator']['decision']=='ABSTAIN'
 assert all(F(p['weight'])>0 for p in d['pairs'])
 for g in ('mutations','historical_mutations'):
  for k,x in a[g].items():
   c=dict(input=x['input'],expected=x['expected']);assert not check(c,x['base']) and check(c,x['mutated']) and x['detected'],k
 assert len(a['mutations'])==2 and len(a['historical_mutations'])==4
 assert len(a['integration']['checks'])==15 and all(a['integration']['checks'].values())
 assert a['integration']['outputs']==read('demo_salida.json')
 assert read('portabilidad.json')['hash']==sha((W/'demo_salida.json').read_bytes())
 matrix=list(csv.DictReader((W/'aplicabilidad.csv').open(encoding='utf8')))
 assert len(matrix)==len({r['variable'] for r in matrix})==64
 assert sum(r['TEAM_MATCH']=='CONDITIONAL' for r in matrix)==49 and sum(r['PLAYER_MATCH']=='CONDITIONAL' for r in matrix)==48
 assert read('integridad_antes.json')==read('integridad_despues.json') and read('exclusiones_antes.json')==read('exclusiones_despues.json')
 if (W/'manifest.json').exists():
  for k,v in read('manifest.json').items():assert sha((W/k).read_bytes())==v,k
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as z:
   m=json.loads(z.read('manifest.json'));assert z.testzip() is None and set(z.namelist())==set(m)|{'manifest.json'} and len(z.namelist())==len(m)+1
   assert all(sha(z.read(k))==v for k,v in m.items())
 return dict(rf=len(groups['rf']),regressions=len(groups['regression']),mandatory=8,integrations=15,mutations_new=2,mutations_historical=4,contracts=64,protected=len(read('integridad_antes.json')),hash=sha((W/'proceso_A.json').read_bytes()))
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))

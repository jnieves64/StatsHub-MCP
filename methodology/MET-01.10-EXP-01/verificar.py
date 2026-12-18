from pathlib import Path
from fractions import Fraction as F
import json,hashlib,csv,sys,zipfile
from comparar import check
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def verify():
 for n in ('sello.json','sello_sucesores.json','sello_adicional.json'):
  for k,v in read(n).items():assert sha((W/k).read_bytes())==v,k
 for k,v in read('fuentes.json')['manifest'].items():
  if k.startswith('demo/'):assert sha((W/k).read_bytes())==v,k
 a=read('proceso_A.json');assert a==read('proceso_B.json')
 cases=read('casos.json')|read('sucesores_y_fronteras.json')|read('casos_adicionales.json')
 assert set(cases)==set(a['cases'])
 discrepancies=read('incidencias_fixtures.json');passed=0
 for k,c in cases.items():
  errors=check(c,a['cases'][k]['result']);assert errors==a['cases'][k]['errors'],k
  if errors:
   assert k in discrepancies and not a['cases']['successor.'+k]['errors']
   assert c['input']['pair']['x']['var']=='EXP-01'
  else:passed+=1
 assert len(discrepancies)==5
 for k,m in a['mutations'].items():
  c=dict(input=m['input'],expected=m['expected']);assert not check(c,m['base']) and check(c,m['mutated']) and m['detected'],k
 assert len(a['mutations'])==4 and all(a['integration']['checks'].values())
 assert a['integration']['outputs']==read('demo_salida.json')
 assert read('portabilidad.json')['hash']==sha((W/'demo_salida.json').read_bytes())
 for k,v in a['cases'].items():
  r=v['result']
  if 'mass' in r and isinstance(r['mass'],dict):assert sum(F(x) for x in r['mass'].values())==1
  for q in r.get('queries',[]):
   if q.get('bounds') and F(q['bounds'][0])!=F(q['bounds'][1]):assert q['value'] is None and q['decision']=='ABSTAIN'
   if q.get('state') in ('INVALID','INCOMPLETE','NOT_APPLICABLE'):assert q['value'] is None and q['decision']=='ABSTAIN'
 matrix=list(csv.DictReader((W/'aplicabilidad.csv').open(encoding='utf8')))
 assert len(matrix)==64 and sum(r['TEAM_MATCH']=='CONDITIONAL' for r in matrix)==49 and sum(r['PLAYER_MATCH']=='CONDITIONAL' for r in matrix)==48
 assert read('antes.json')==read('despues.json') and read('exclusiones_antes.json')==read('exclusiones_despues.json')
 if (W/'manifest.json').exists():
  for k,v in read('manifest.json').items():assert sha((W/k).read_bytes())==v,k
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as z:
   m=json.loads(z.read('manifest.json'));assert z.testzip() is None and set(z.namelist())==set(m)|{'manifest.json'} and len(z.namelist())==len(m)+1
   assert all(sha(z.read(k))==v for k,v in m.items())
 return dict(cases=len(cases),passed=passed,fixture_discrepancies=len(discrepancies),integrations=len(a['integration']['checks']),mutations=4,contracts=64,protected=len(read('antes.json')),hash=sha((W/'proceso_A.json').read_bytes()))
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))

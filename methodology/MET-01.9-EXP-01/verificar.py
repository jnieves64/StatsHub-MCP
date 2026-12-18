"""Independent verifier of frozen expectations, provenance and package."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,csv,sys,zipfile
from comparar import check
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def verify():
 for name in ('sello.json','sello_impacto.json','sello_limites.json'):
  for k,v in read(name).items():assert sha((W/k).read_bytes())==v,k
 for k,v in read('fuentes.json')['manifest'].items():
  if k.startswith('demo/'):assert sha((W/k).read_bytes())==v,k
 a=read('proceso_A.json');b=read('proceso_B.json');assert a==b
 cases=read('casos.json')|read('casos_impacto.json')|read('casos_limites.json')
 assert set(cases)==set(a['cases'])
 groups={}
 for k,c in cases.items():
  r=a['cases'][k]['result'];assert not check(c,r),k
  g=k.split('.')[0];groups[g]=groups.get(g,0)+1
 for k,m in a['mutations'].items():
  c=dict(input=m['input'],expected=m['expected'])
  assert not check(c,m['base']) and check(c,m['mutated']) and m['detected'],k
 assert len(a['mutations'])==4 and len(a['integration']['checks'])==15 and all(a['integration']['checks'].values())
 assert a['integration']['outputs']==read('demo_salida.json')
 for r in a['integration']['outputs'][:2]:
  assert r['probability']['context']['CT_link']['materialization_id']==r['adjusted']['materialization_id']
  assert r['probability']['context']['inputs']['source']['fixture_id']==r['adjusted']['materialization_id']
  assert F(r['base']['value'])*F(r['adjusted']['factor'])==F(r['adjusted']['value'])
 p=read('portabilidad.json');assert p['executed'] and p['same_output'] and p['hash']==sha((W/'demo_salida.json').read_bytes())
 matrix=list(csv.DictReader((W/'aplicabilidad.csv').open(encoding='utf8')))
 assert len(matrix)==len({r['variable'] for r in matrix})==64
 assert sum(r['TEAM_MATCH']=='CONDITIONAL' for r in matrix)==49 and sum(r['PLAYER_MATCH']=='CONDITIONAL' for r in matrix)==48
 assert read('antes.json')==read('despues.json') and read('exclusiones_antes.json')==read('exclusiones_despues.json')
 if (W/'manifest.json').exists():
  for k,v in read('manifest.json').items():assert sha((W/k).read_bytes())==v,k
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as z:
   m=json.loads(z.read('manifest.json'));assert z.testzip() is None and set(z.namelist())==set(m)|{'manifest.json'} and len(z.namelist())==len(m)+1
   assert all(sha(z.read(k))==v for k,v in m.items())
 return dict(cases=len(cases),groups=groups,controls=15,mutations=4,contracts=64,protected=len(read('antes.json')),hash=sha((W/'proceso_A.json').read_bytes()))
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))

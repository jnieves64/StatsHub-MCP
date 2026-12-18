from pathlib import Path
from fractions import Fraction as F
import hashlib,json,csv,sys,zipfile
from comparar_RF import check_RF
from comparar import check
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def uid(v):return sha(json.dumps(v,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode())
def verify():
 for n in ('sello.json','sello_sucesores.json','sello_adicional.json','sello_RF.json','sello_frontera.json','sello_soporte.json'):
  for k,v in read(n).items():assert sha((W/k).read_bytes())==v,(n,k)
 manifest=read('fuentes_RF.json')['manifest']
 for k,v in manifest.items():
  if k.startswith('demo/') and k!='demo/dependencia.py':assert sha((W/k).read_bytes())==v,k
  if k in ('casos.json','casos_adicionales.json','sucesores_y_fronteras.json','comparar.py','aplicabilidad.csv','relaciones.json','reglas_integridad.csv','antecedentes.json'):
   assert sha((W/k).read_bytes())==v,k
 a=read('proceso_A.json');assert a==read('proceso_B.json')
 new=read('casos_RF.json')|read('casos_frontera.json')|read('caso_soporte.json')
 historical=read('casos.json')|read('casos_adicionales.json')|read('sucesores_y_fronteras.json')
 assert set(new)==set(a['rf']) and set(historical)==set(a['regression'])
 baseline=read('baseline.json');mandatory=0
 for k,c in new.items():
  r=a['rf'][k]['result'];assert not check_RF(c,r),k
  if k.startswith('RF-MD'):
   mandatory+=1;assert baseline[k]['errors'] and baseline[k]['result']['state']=='OBSERVED'
   assert r['marginals']==baseline[k]['result']['marginals']
 assert mandatory==6 and len(new)==35
 comp=read('comparacion_historica.json');old_errors=read('incidencias_fixtures.json')
 assert len(comp)==len(historical)==65 and len(old_errors)==5
 for k,c in historical.items():
  r=a['regression'][k];h=uid(r);assert comp[k]['original']==comp[k]['actual']==h and comp[k]['equal']
  errs=check(c,r['result']);assert errs==r['errors']
  if errs:assert k in old_errors and not a['regression']['successor.'+k]['errors']
 assert sum(not r['errors'] for r in a['regression'].values())==60
 for g,n in [('mutations',3),('historical_mutations',4)]:
  assert len(a[g])==n
  for k,r in a[g].items():
   c=dict(input=r['input'],expected=r['expected']);assert not check_RF(c,r['base']) and check_RF(c,r['mutated']) and r['detected'],k
 assert len(a['integration']['checks'])==14 and all(a['integration']['checks'].values())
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
 return dict(mandatory=mandatory,rf=len(new),historical=65,historical_conforming=60,historical_fixture_discrepancies=5,historical_exact=65,integrations=14,mutations_new=3,mutations_historical=4,contracts=64,protected=len(read('integridad_antes.json')),hash=sha((W/'proceso_A.json').read_bytes()))
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))

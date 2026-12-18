"""Independent evidence verifier. Does not import probabilistico or historical motors."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
import hashlib,json,csv,sys,zipfile
from comparar import check
W=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def read(n):return json.loads((W/n).read_bytes())
def verify():
 for seal in ('sello.json','sello_adicional.json','sello_tabla.json'):
  for k,v in read(seal).items():assert sha((W/k).read_bytes())==v,k
 a=read('proceso_A.json');b=read('proceso_B.json');assert a==b
 cases=read('casos_utf8.json')|read('casos_adicionales.json')|read('casos_tabla.json')
 frozen=read('casos.json')
 assert all(cases[k]['expected']==v['expected'] for k,v in frozen.items())
 assert set(cases)==set(a['cases'])
 intervals=0
 for k,c in cases.items():
  r=a['cases'][k]['result'];assert not check(c,r),k
  for idx,exp in c['expected']['prob'].items():
   q=r['queries'][int(idx)]
   with localcontext() as ctx:
    ctx.prec=85
    f=F(exp);target=D(f.numerator)/D(f.denominator);v=D.from_float(q['value']);err=D(q['error'])
    assert abs(v-target)<=err+D('1e-78'),(k,idx)
    ft=F(q['tolerance']);assert err<=D(ft.numerator)/D(ft.denominator)
    intervals+=1
 table=a['cases']['FP-01.base']['result']['queries'][7]
 assert abs(sum(v for _,v in table['table'])-table['value'])<1e-12
 assert abs(table['omitted']+table['value']-1)<1e-12
 assert all(a['integration']['checks'].values())
 outputs=a['integration']['outputs']
 for r,expected in zip(outputs,['15','15','15','15','189/100','189/100']):assert F(r['mean'])==F(expected)
 assert F(outputs[4]['variance'])==F('37449/10000') and outputs[6]['state']=='INCOMPLETE'
 assert all(v['detected'] for v in a['mutations'].values())
 rows=list(csv.DictReader((W/'aplicabilidad.csv').open(encoding='utf8')))
 assert len(rows)==len({(r['variable'],r['model']) for r in rows})==320
 assert sum(r['TEAM_MATCH']=='CONDITIONAL' and r['model']=='MP-01' for r in rows)==49
 assert sum(r['PLAYER_MATCH']=='CONDITIONAL' and r['model']=='MP-01' for r in rows)==48
 assert read('antes.json')==read('despues.json')
 if (W/'manifest.json').exists():
  for k,v in read('manifest.json').items():assert sha((W/k).read_bytes())==v,k
 if len(sys.argv)>1:
  p=Path(sys.argv[1])
  with zipfile.ZipFile(p) as z:
   m=json.loads(z.read('manifest.json'));assert z.testzip() is None
   assert set(z.namelist())==set(m)|{'manifest.json'}
   assert all(sha(z.read(k))==v for k,v in m.items())
 return dict(cases=len(cases),intervals=intervals,integrations=len(a['integration']['checks']),mutations=len(a['mutations']),matrix=len(rows),protected=len(read('antes.json')),reproducibility=sha((W/'proceso_A.json').read_bytes()))
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))

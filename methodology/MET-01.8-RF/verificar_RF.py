"""Local independent evidence verifier, using no historical or corrected motor."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
import hashlib,json,csv,sys,zipfile
from comparar_RF import rfcheck
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def verify():
 for n in ('sello.json','sello_adicional.json','sello_tabla.json','sello_RF.json','sello_frontera.json','sello_MI.json'):
  for k,v in read(n).items():assert sha((W/k).read_bytes())==v,(n,k)
 historical=read('fuentes_RF.json')['manifest']
 for k,v in historical.items():
  if k.startswith('demo/') and k!='demo/probabilistico.py':assert sha((W/k).read_bytes())==v,k
  if k in ('casos_utf8.json','casos_adicionales.json','casos_tabla.json','aplicabilidad.csv','comparar.py','antecedentes.json'):
   assert sha((W/k).read_bytes())==v,k
 a=read('proceso_A.json');b=read('proceso_B.json');assert a==b
 baseline=read('baseline.json')
 groups={'rf':read('casos_RF.json'),'successors':read('sucesores.json'),'boundary':read('casos_frontera.json')|read('casos_MI.json'),'literal':read('casos_utf8.json')|read('casos_adicionales.json')|read('casos_tabla.json')}
 discrepancies=read('contraste_literal.json')
 counts={};intervals=0
 with localcontext() as ctx:
  ctx.prec=230
  r=D('1e100');mu=D(2);p=r/(r+mu);p0=(r*p.ln()).exp();p1=p0*r*(1-p)
  for x,y in zip([p0,p1,p0+p1],read('oraculo_NB2.json')['probabilities']):assert abs(x-D(y))<D('1e-118')
  for i,ref in enumerate((p0,p1,p0+p1)):
   q=a['cases']['rf']['RF-MP01.1']['result']['queries'][i]
   assert q['value'] is not None and abs(D.from_float(q['value'])-ref)<=D(q['error'])<=D('1e-12')
 for g,cases in groups.items():
  assert set(cases)==set(a['cases'][g])
  passed=0
  for k,c in cases.items():
   result=a['cases'][g][k]['result'];errs=rfcheck(k,c,result)
   assert errs==a['cases'][g][k]['errors'],(g,k)
   if errs:
    assert g=='literal' and k in discrepancies and not a['cases']['successors'][k]['errors']
    assert result['value'] is None and result['decision']=='ABSTAIN'
   else:
    passed+=1
    with localcontext() as ctx:
     ctx.prec=220
     for i,value in c['expected']['prob'].items():
      q=result['queries'][int(i)];ref=F(value);target=D(ref.numerator)/D(ref.denominator)
      assert abs(D.from_float(q['value'])-target)<=D(q['error'])+D('1e-78'),(g,k,i)
      intervals+=1
   if g=='rf' and k.startswith('RF-MP'):assert baseline[g][k]['errors'] and not errs
  counts[g]=dict(total=len(cases),pass_count=passed)
 assert counts['literal']==dict(total=62,pass_count=52) and len(discrepancies)==10
 assert len(a['integration']['checks'])==15 and all(a['integration']['checks'].values())
 assert a['integration']['outputs']==read('demo_salida.json')
 for m,x in a['mutations'].items():
  case=dict(input=x['input'],expected=x['expected'])
  assert not rfcheck(x['case'],case,x['base']) and rfcheck(x['case'],case,x['mutated']) and x['detected'],m
 assert len(a['mutations'])==6
 matrix=list(csv.DictReader((W/'aplicabilidad.csv').open(encoding='utf8')))
 assert len(matrix)==len({(x['variable'],x['model']) for x in matrix})==320
 assert read('integridad_antes.json')==read('integridad_despues.json')
 assert read('exclusiones_antes.json')==read('exclusiones_despues.json')
 if (W/'manifest.json').exists():
  for k,v in read('manifest.json').items():assert sha((W/k).read_bytes())==v,k
 if len(sys.argv)>1:
  with zipfile.ZipFile(sys.argv[1]) as z:
   m=json.loads(z.read('manifest.json'))
   assert z.testzip() is None and len(z.namelist())==len(m)+1 and set(z.namelist())==set(m)|{'manifest.json'}
   for k,v in m.items():assert sha(z.read(k))==v,k
 return dict(groups=counts,intervals=intervals,integrations=15,mutations=6,relationships=320,protected=len(read('integridad_antes.json')),hash=sha((W/'proceso_A.json').read_bytes()))
if __name__=='__main__':print(json.dumps(verify(),sort_keys=True))

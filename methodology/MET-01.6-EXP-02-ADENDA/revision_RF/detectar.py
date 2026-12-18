from local import *
import difflib,types,ast,subprocess
from fractions import Fraction as F
def prior(path,key):
 node=next(n for n in ast.parse(path.read_text('utf8')).body if isinstance(n,ast.Assign) and n.targets[0].id==key)
 return [ast.literal_eval(x) for x in node.value.elts[:6]]
ad=prior(H/'mutarB.py','items')
mc=prior(R/'mutantes.py','changes')
edits=[
 ('colectivo','proportion and x>1','False','RF-01'),
 ('colectivo','checked_output(contract,block,val,components)','checked_output(contract,None,val,components)','RF-02'),
 ('ajuste','if key in meta and meta[key]!=o[field]:return B','if False:return B','RF-03'),
 ('ajuste',"if not isinstance(meta['target'],(list,tuple)) or not meta['target']:return B","if False:return B",'RF-04'),
 ('colectivo','except (ValueError,TypeError,OverflowError):return B','except (TypeError,OverflowError):return B','RF-05'),
 ad[0],ad[1],ad[2],ad[5],mc[3],mc[4]]
ids=['RF-01','RF-02','RF-03','RF-04','RF-05','MUT-AD01','MUT-AD02','MUT-AD03','MUT-AD06','MUT-MCC04','MUT-MCC05']
if len(sys.argv)==1:
 clean=hashes(L);rows=[]
 for i,key in enumerate(ids):
  row=json.loads(subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(W/'lanzar.py'),'revision_RF/arranque.py','detectar.py',str(i)]))
  print(key,str(row['observado'])[:90]);rows.append(row)
  assert clean==hashes(L)
 write('detectores.json',rows)
else:
 boot();i=int(sys.argv[1]);n,a,b,k=edits[i];src=(L/(n+'.py')).read_text('utf8');assert src.count(a)==1
 alt=src.replace(a,b)
 m=types.ModuleType(n);sys.modules[n]=m
 exec(compile(alt,n+'.py','exec'),vars(m))
 import ensayar_v2 as test
 if i<5:
  t=test.planrf()[k]
  r=test.execute(t)['direct'];base=readrf('P1.json')[k]['direct']['raw']
  field=lambda v:v['results'][3] if i in (2,3) else v['auxiliary']
  base=field(base)
  if i<3:
   error=field(r['raw']);assert error['decision'][0]=='EMIT' and abs(error['value']-[2,F(1,4),2][i])<=1e-9
  else:
   error=r
   assert r['exception']==('TypeError' if i==3 else 'ValueError') and any(x[1]==('integrated' if i==3 else 'accreditation_time') for x in r['route'])
 elif i<9:
  r=test.residual(k,get('plan.json')['residuales'][k],test.cases)
  base=readrf('P1reg.json')['rutas'][k]['helper']
  if i==8:
   error=r['helper'];assert error['exception']=='ValueError' and any(x[1]=='total' for x in error['route'])
  else:
   error=r['helper']['raw'];assert error==[F(3,2),.5,10][i-5]
 else:
  obj,bs,kw=test.p.inputs6(test.cases[k])
  if i==10:kw['cfg']['operation']='total'
  error=test.co.direct(obj,bs,**kw)['auxiliary']
  base=readrf('P1reg.json')['PC'].get(k) or readrf('P1reg.json')['rutas']['tercero']['direct']['auxiliary']
  assert error['value']==[13,26][i-9] and error['decision'][0]=='EMIT'
 print(dump(dict(id=ids[i],caso=k,base=base,observado=error,diff=''.join(difflib.unified_diff(src.splitlines(True),alt.splitlines(True),n,n+'.mut')))))

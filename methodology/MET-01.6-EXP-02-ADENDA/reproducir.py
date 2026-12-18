import custodia as c
import sys,traceback
from copy import deepcopy
from fractions import Fraction as F
side=sys.argv[1];assert side in ('uno','dos')
planA=c.get('plan.json');seal=c.get('sello.json')
assert all(c.sha((c.W/k).read_bytes())==h for k,h in seal['hashes'].items())
assert c.refs()==c.get('fuentes.json')['refs']
start=c.stamp()
sys.path[:0]=[str((c.W/side).resolve()),str((c.W/'dos').resolve())]
import pre
pre.W=c.W/side
import puente as p,colectivo as co,ajuste as fit,transporte as tr
assert all(c.Path(mod.__file__).resolve().parent==(c.W/side).resolve() for mod in (co,fit,tr))
cases,_=p.build()
for key,x in planA['inputs'].items():assert c.json.loads(c.dump(cases['PC-MC'+key]))==x
rows={}
def call(f,*args,**kwargs):
 calls=[]
 def record(frame,event,arg):
  if event=='call' and frame.f_code in [fit.coefficient.__code__,fit.fit.__code__]:calls.append(frame.f_code.co_name)
 sys.setprofile(record)
 try:return dict(raw=f(*args,**kwargs),calls=calls)
 except (TypeError,ValueError) as e:
  return dict(exception=type(e).__name__,message=str(e),route=[(c.Path(t.filename).name,t.name,t.lineno) for t in traceback.extract_tb(e.__traceback__)],calls=calls)
 finally:sys.setprofile(None)
if side=='uno':
 for k in sorted(set(planA['adversarios'])|set(planA['complementos'])):
  cs=cases['PC-MC'+k];a=cs['input'];i=int(k[:2])
  r=rows[k]={'principal':call(p.before,i,a)}
  if k in ['06.(0, None, 12)','07.0','07.2']:
   o,bs,kw=p.inputs6(cs)
   for s in ('P','C','b'):bs.setdefault(s,dict(rows=[],frame=[]))
   r['api']=call(co.direct,o,bs,kw['alpha'],1)
  if i==11:r['emision']=call(co.emit,r['principal']['raw'],a['o'],1,1)
else:
 cache=co.Facade()
 for k,test in planA['residuales'].items():
  obj,bs,kw=p.inputs6(deepcopy(cases[test['id']]))
  cfg=kw['cfg'];target=test['target']
  for name,val in test['changes'].items():
   if name=='available':bs['P']['rows'][0]['available']=val
   elif name=='proof':cfg['proof'].update(val)
   elif name=='transfer':cfg['transfer']['proof'].update(val)
   else:cfg[name]=F(val) if name=='x' else val
  r=rows[k]=dict(input=[obj,bs,kw])
  for route,fn in [('direct',co.direct),('facade',cache.evaluate),('cache',cache.evaluate)]:
   size=len(cache.memo);r[route]=call(fn,obj,bs,**kw);r[route]['memo']=[size,len(cache.memo)]
  if target=='fit':r['helper']=call(fit.fit,**cfg['training'])
  if target=='signal':r['helper']=call(tr.signal,obj,**bs['P'])
  if target=='mix':r['helper']=call(co.weighted,[15,F(56,3)],cfg['weights'],cfg['graph'])
  if target=='transfer':r['helper']=call(co.transfer,cfg['x'],cfg['transfer'],obj)
  if target=='adjust':r['helper']=call(co.adjust,cfg['x'],cfg['tags'],'home',cfg['factor'])
  if target=='P':r['helper']=call(co.proportions,obj['var'],cfg['pairs'])
  if target=='total':r['helper']=call(co.total,obj,p.other(cases[test['id']]['input']),cfg['x'],cfg['y'],cfg['frame'])
  if target=='coefficient':
   q=cfg['proof'];r['helper']=call(fit.coefficient,obj['var'],cfg['eta'],q['source'],q['time'],cfg['e'],obj['cut'],proof=q)
  if k in planA['primarios'] or target=='fit':print(k,[(s,v.get('exception',v.get('calls'))) for s,v in r.items() if s!='input'])
assert c.refs()==c.get('fuentes.json')['refs']
with (c.W/(side+'.json')).open('x',encoding='utf8') as f:f.write(c.dump(dict(inicio=start,fin=c.stamp(),sello=c.sha((c.W/'sello.json').read_bytes()),rows=rows)))
print(side,len(rows))

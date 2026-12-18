from soporte import *
import traceback
from copy import deepcopy
from fractions import Fraction as F
import custodia as c
import puente as p, colectivo as co, ajuste as fit, transporte as tr
def call(f,*args,**kwargs):
 calls=[]
 def record(frame,event,arg):
  if event=='call' and frame.f_code in [fit.coefficient.__code__,fit.fit.__code__]:calls.append(frame.f_code.co_name)
 sys.setprofile(record)
 try:return dict(raw=f(*args,**kwargs),calls=calls)
 except (TypeError,ValueError) as e:
  return dict(exception=type(e).__name__,message=str(e),route=[(c.Path(t.filename).name,t.name,t.lineno) for t in traceback.extract_tb(e.__traceback__)],calls=calls)
 finally:sys.setprofile(None)
def residual(k,test,cases):
  obj,bs,kw=p.inputs6(deepcopy(cases[test['id']]))
  cfg=kw['cfg'];target=test['target']
  for name,val in test['changes'].items():
   if name=='available':bs['P']['rows'][0]['available']=val
   elif name=='proof':cfg['proof'].update(val)
   elif name=='transfer':cfg['transfer']['proof'].update(val)
   else:cfg[name]=F(val) if name=='x' else val
  cache=co.Facade()
  r=dict(input=[obj,bs,kw])
  for route,fn in [('direct',co.direct),('facade',cache.evaluate),('cache',cache.evaluate)]:
   size=len(cache.memo);r[route]=call(fn,obj,bs,**kw);r[route]['memo']=[size,len(cache.memo)]
  if target=='fit':r['helper']=call(fit.fit,**cfg['training'])
  if target=='signal':r['helper']=call(tr.signal,obj,**bs['P'])
  if target=='mix':r['helper']=call(co.weighted,[15,F(56,3)],cfg['weights'],cfg['graph'])
  if target=='transfer':r['helper']=call(co.transfer,cfg['x'],cfg['transfer'],obj)
  if target=='adjust':r['helper']=call(co.adjust,cfg['x'],cfg['tags'],'home',cfg['factor'],obj['var'])
  if target=='P':r['helper']=call(co.proportions,obj['var'],cfg['pairs'])
  if target=='total':r['helper']=call(co.total,obj,p.other(cases[test['id']]['input']),cfg['x'],cfg['y'],cfg['frame'])
  if target=='coefficient':
   q=cfg['proof'];r['helper']=call(fit.coefficient,obj['var'],cfg['eta'],q['source'],q['time'],cfg['e'],obj['cut'],proof=q)

  return r
def project(r):
 for key in ('direct','facade','cache','helper'):
  assert 'raw' in r[key],r[key].get('exception')
 return dict(input=r['input'],calls={k:r[k]['calls'] for k in ('direct','facade','cache','helper')},hit=r['facade']['memo']==[0,1] and r['cache']['memo']==[1,1],**{k:r[k]['raw'] for k in ('direct','facade','cache','helper')})

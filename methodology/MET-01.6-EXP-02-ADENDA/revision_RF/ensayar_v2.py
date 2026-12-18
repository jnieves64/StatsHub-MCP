from oraculoRF import *
boot()
from rutas import p,co,fit,call,residual,project
from copy import deepcopy
cases,ex=p.build();planA=get('plan.json')['residuales']
def prepare(t):
 a=planA[t['template']]
 o,bs,kw=p.inputs6(deepcopy(cases[a['id']]))
 cfg=kw['cfg']
 for k,v in deepcopy(a['changes']).items():
  if k!='transfer':cfg[k]=v
 for k,v in t['changes'].items():
  if k=='values':cfg[k]=v
  elif k in ('base','eligible'):cfg['proof'][k]=v
  elif k=='proof':cfg['transfer']['proof']['time']=v
  elif k=='transfer':cfg['transfer']['time']=v
  else:cfg['metadata'][k]=v
 return o,bs,kw
def execute(t):
 obj,bs,kw=prepare(t);cache=co.Facade()
 routes={}
 for key,fn in [('direct',co.direct),('facade',cache.evaluate),('cache',cache.evaluate)]:
  n=len(cache.memo);r=call(fn,obj,bs,**kw);r['memo']=[n,len(cache.memo)];routes[key]=r
 cfg=kw['cfg']
 if t['template']=='FC15':routes['helper']=call(fit.integrated,obj,cfg,{})
 if t['template']=='AC-03ok':routes['helper']=call(co.transfer,cfg['x'],cfg['transfer'],obj)
 return routes
if __name__=='__main__':
 tag=sys.argv[1]
 assert all(sha((E/k).read_bytes())==h for k,h in readrf('sello.json')['instrumentos'].items())
 if tag=='base':assert hashes(L)==readrf('copia.json')
 tests=planrf();out={};refs=read('A.json')['routes']
 for k,t in tests.items():
  r=execute(t);out[k]=r
  if k in ['RF-0'+str(i) for i in range(1,6)]:
   v=r['direct'];a=v.get('raw',{});print(k,v.get('exception') or a.get('auxiliary',a['results'][3])['value'])
 write(tag+'.json',out)
 if tag!='base':
  for k,t in tests.items():
   r=out[k];x=r['direct']['raw']
   assert x==r['facade']['raw']==r['cache']['raw'] and r['cache']['memo']==[1,1] and not r['cache']['calls']
   v=check(k,t,json.loads(dump(x)),refs[t['template']]['direct'])
   if 'helper' in r:assert json.loads(dump(r['helper']['raw']))==(v['state'] if v['value']==None else v['value'])
   if t['template']=='FC15' and v['value']==None:assert 'fit' not in r['direct']['calls']
  print(len(out),'OK')

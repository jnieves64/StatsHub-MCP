from local import *
boot()
import probar
from rutas import p,residual,project
from comparadorB import compare
from copy import deepcopy
def run():
 cases,ex=p.build()
 plan=get('plan.json')['residuales']
 routes={k:project(residual(k,t,cases)) for k,t in plan.items()}
 prev=read('A.json')['routes']
 for k,t in plan.items():
  compare(k,t,routes[k],routes)
  assert json.loads(dump(routes[k]))==prev[k],k
 reused={v['id']:k for k,v in plan.items() if set(v['changes'])<= {'operation'} or k=='AC-03ok'}
 extra={}
 cache=p.Facade()
 for k,c in cases.items():
  if k in reused or c['model']!=0:continue
  r=probar.check(k,c,ex[k],cache)
  assert r['status']=='PASS',k
  extra[k]=r['actual']
 return dict(rutas=routes,PC=extra)
if __name__=='__main__':
 data=run();write(sys.argv[1]+'reg.json',data)
 print(len(data['rutas']),list(data['PC']))

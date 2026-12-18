from soporte import *
loadwork()
from rutas import residual,project,p
from comparadorB import compare
import seleccion,probar
from copy import deepcopy
tag=sys.argv[1]
cases,expected=p.build()
planA=get('plan.json')
routes={}
for k,t in planA['residuales'].items():
 r=residual(k,t,cases)
 routes[k]=project(r)
assert all(r['input']==get_input for r,get_input in [(json.loads(dump(v)),a['input']) for v,a in [(routes[k],x) for k,x in get('dos.json')['rows'].items()]])
for k,r in routes.items():compare(k,planA['residuales'][k],r,routes)
reuse={t['id']:k for k,t in planA['residuales'].items() if set(t['changes'])<= {'operation'} or k=='AC-03ok'}
pc={};cache=p.Facade()
for k,c in cases.items():
 if k in reuse:
  route=routes[reuse[k]]
  obj,bs,kw=p.inputs6(c)
  if int(k[5:7])>=17:kw['cfg']['operation']='subset' if k.startswith('PC-MC18') else 'total'
  assert dump([obj,bs,kw])==dump(route['input'])
  v=route['direct'];j=c['model']
  x=v['results'][j-1] if j else v['auxiliary']
  r=dict(actual=x,ref=reuse[k],status='PASS')
 else:
  r=probar.check(k,c,expected[k],cache)
  r['trace_id']=sha(dump(r.pop('trace')).encode())
 assert r['status']=='PASS',k
 pc[k]=r
hist,grid,ev=seleccion.run({k:routes[k]['helper'] for k in ('FC15','PT09')})
old=json.loads((R/'expectativas.json').read_bytes())
reg={k:v for k,v in hist.items() if v is not None}
for k,x in reg.items():assert probar.eq(x,old[k],k in ('FC-15','PT-MC08','PT-MC10','PT-MC11')),k
obj=dict(routes=routes,pc=pc,reg=reg,matrix=grid,fits=ev['fits'])
put(tag+'.json',obj)
put(tag+'_pid.json',os.getpid())
print(len(routes),len(reuse),len(pc),len(reg),len(grid),sha(dump(obj).encode()))

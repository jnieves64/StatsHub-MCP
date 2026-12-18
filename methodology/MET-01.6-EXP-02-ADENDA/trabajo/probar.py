from puente import *
from plan import build
def eq(x,y,approx=False):
 if isinstance(y,list):return type(x)==list and len(x)==len(y) and all(eq(a,b,approx) for a,b in zip(x,y))
 if type(y)==bool or type(x)==bool:return type(y)==type(x) and x==y
 try:return math.isclose(float(F(x)),float(F(y)),abs_tol=1e-9,rel_tol=1e-8) if approx else F(x)==F(y)
 except (TypeError,ValueError):return x==y
def check(k,c,ex,cache):
 obj,bs,kw=inputs6(c);i=int(k[5:7]);j=c['model']
 if i>=17:kw['cfg']['operation']='subset' if i==18 else 'total'
 v=direct(obj,bs,**kw)
 b=cache.evaluate(obj,bs,**kw);cached=cache.evaluate(obj,bs,**kw)
 assert dump(v)==dump(b)==dump(cached),k
 if isinstance(v,str):
  r=dict(state=v,value=None,decision=['ABSTAIN',v],dependencies=['objetivo'],inactive={})
  if i==12:assert classify(obj['var'],4)['estado']==N
 else:
  assert len(v['results'])==6
  r=v['results'][j-1] if j else v['auxiliary']
 ok=eq(r['value'],ex['value'],j==4) and r['state']==ex['state'] and r['decision'][0]==ex['decision']
 return dict(expected=ex,actual=r,status='PASS' if ok else 'FAIL',routes=['direct','Facade','cache'],trace=v)
if __name__=='__main__':
 cases,oracle=build();a=Facade();out={}
 for k,c in cases.items():
  r=out[k]=check(k,c,oracle[k],a)
  if r['status']!='PASS':print(k,r['actual']['state'],r['actual']['value'],r['actual']['decision'])
 obj,bs,kw=inputs6(cases['PC-MC13.6True'])
 identities=[]
 for key in ('id','source','version'):
  arg=deepcopy(kw);arg['cfg']['proof'][key]='changed'
  v=direct(obj,bs,**arg)
  assert v==a.evaluate(obj,bs,**arg)
  identities.append(v['materialization_id'])
 assert len(set(identities+[out['PC-MC13.6True']['trace']['materialization_id']]))==4
 save(sys.argv[1]+'_identity.json',identities)
 save(sys.argv[1]+'_pc.json',out)
 hist,grid,ev=run()
 ex=get('expectativas.json')
 bad=[k for k,x in hist.items() if not eq(x,ex[k],k in ('FC-15','PT-MC08','PT-MC10','PT-MC11'))]
 print(len(out),len(hist),bad)
 save(sys.argv[1]+'_reg.json',dict(cases=hist,matrix=grid,fits=ev['fits'],exposure=ev['exposure']))
 save(sys.argv[1]+'_pid.json',os.getpid())

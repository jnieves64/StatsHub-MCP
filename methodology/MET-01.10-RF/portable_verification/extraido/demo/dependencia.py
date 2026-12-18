"""Synthetic bivariate laws, identification bounds and paired association."""
from copy import deepcopy
from fractions import Fraction as F
from decimal import Decimal as D,localcontext,DecimalException
import math
import probabilistico as mp
import contexto_tactico as ct
rf=mp.rf;m=rf.m
B,I,N=mp.BAD,mp.INC,mp.NA
ST=(B,I,N)
need=mp.need;Reject=mp.Rejection;num=mp.num
class PairedRejection(Reject):
 def __init__(self,state,detail):super().__init__(state);self.detail=detail
SUBSETS={('OFF-01','OFF-02'),('DIS-01','DIS-02'),('DEF-07','DEF-08'),('DEF-09','DEF-10')}
def require_int(x):need(type(x) is int);return x
def nonnegative(x):return mp.nonnegative(x)
def reject(s):return dict(state=s,value=None,decision='ABSTAIN',cause=s)
def status(e):return str(e) if str(e) in ST else B
def safe(fn,*args):
 try:return fn(*args)
 except Reject as e:return reject(status(e))
 except (OverflowError,DecimalException):return reject(I)
 except (ValueError,TypeError,KeyError,ArithmeticError,AttributeError,IndexError,StopIteration) as e:return reject(status(e))
def seal(out,args):
 d=mp.mi.clean(out|dict(config_id=mp.uid(args),version='1.0.0',nature='synthetic bivariate candidate'))
 d['materialization_id']=mp.uid(d);return d
def decision(q):
 need(isinstance(q,dict));d=q.get('decision','EMIT');need(d in ('EMIT','ABSTAIN'))
 if 'state' in q:need(q['state'] in ('OBSERVED','ZERO'),q['state'] if q['state'] in ST else B)
 return d
def policy_decision(pair,policy,estimands=None):
 if policy is None:return 'ABSTAIN'
 need(isinstance(policy,dict) and type(policy.get('synthetic')) is bool)
 if 'available' in policy:proof(policy,pair['x'])
 return pair_context(policy,pair,estimands)
def authorized(o,policy,active):
 pd=policy_decision(dict(x=o[0],y=o[1]),policy)
 return 'EMIT' if policy and policy['synthetic'] and pd=='EMIT' and all(v=='EMIT' for v in active) and all(t['asof']=='AS_KNOWN' for t in o) else 'ABSTAIN'
def proof(q,o):
 need(q is not None,I);need(isinstance(q,dict));mp.check_available(q,o)
 need(q.get('source') and q.get('revision') is not None,I)
 need(type(q['revision']) in (str,int) and bool(q['revision']))
 return decision(q)
def pair_context(q,pair,estimands=None):
 # The outer context is oriented to X; optional side-specific declarations
 # refer to the corresponding objective, never to a historical observation.
 def context(part,o):
  need(isinstance(part,dict))
  if 'available' in part:mp.check_available(part,o)
  mp.check_context(part,o)
  if estimands is not None and 'estimands' in part:need(part['estimands']==estimands)
  return decision(part)
 decisions=[context(q,pair['x'])]
 scopes=[q]
 if 'pair' in q:
  nested=q['pair'];decisions.append(context(nested,pair['x']));scopes.append(nested)
 for scope in scopes:
  for side in ('x','y'):
   if side in scope:decisions.append(context(scope[side],pair[side]))
 return 'EMIT' if all(v=='EMIT' for v in decisions) else 'ABSTAIN'
def pair_proof(q,pair,estimands=None):
 dec=proof(q,pair['x']);context_dec=pair_context(q,pair,estimands)
 return 'EMIT' if dec==context_dec=='EMIT' else 'ABSTAIN'
def same_objective(a,b):
 need(isinstance(a,dict) and isinstance(b,dict))
 need(all(mp.same_context_value(k,a.get(k),b.get(k)) for k in mp.KEYS if k in a or k in b))
def objective(o):
 c=mp.objective(o);need(c['naturaleza']=='conteo' and not o['var'].startswith('EXP-'),N);return c
def scope(pair,rel):
 x,y=pair['x'],pair['y'];objective(x);objective(y)
 for k in ('game','cut','start','league','season','mode','unit','asof'):
  need(mp.same_context_value(k,x[k],y[k]))
 dec=pair_proof(rel,pair);need(rel.get('authorized') is True and rel.get('comparable') is True,I)
 need(rel.get('x') and rel.get('y'),I);same_objective(rel['x'],x);same_objective(rel['y'],y)
 kind=rel.get('kind');need(kind in ('IDENTICAL','SUBSET','DISJOINT','ASSOCIATION'))
 same_entity=x['team']==y['team'] and x.get('player')==y.get('player')
 if x['team']==y['team']:need(x['rival']==y['rival'] and x['home']==y['home'])
 else:need(x['team']==y['rival'] and y['team']==x['rival'] and x['home']!=y['home'])
 if x['unit']=='PLAYER_MATCH':
  if same_entity:need(x['role']==y['role'] and x['regime']==y['regime'])
  else:need(rel.get('scenario_compatible') is True,I)
 if x['period']!=y['period']:
  need(kind=='DISJOINT' and rel.get('period_partition') is True)
  need(x['var']==y['var'] and same_entity and 'REG' not in (x['period'],y['period']))
 equivalent=same_entity and x['period']==y['period'] and x['var']==y['var']
 subset=same_entity and x['period']==y['period'] and (x['var'],y['var']) in SUBSETS
 reverse=same_entity and x['period']==y['period'] and (y['var'],x['var']) in SUBSETS
 if equivalent:need(kind=='IDENTICAL')
 if subset or reverse:need(kind=='SUBSET' and subset)
 if kind=='IDENTICAL':need(equivalent and rel.get('equivalent') is True)
 if kind=='SUBSET':need(subset and rel.get('subset') is True)
 if kind=='DISJOINT':
  need(not equivalent and not subset and not reverse)
  need(rel.get('partition') is True and rel.get('coverage') in ('partial','complete'),I)
  if x['unit']=='PLAYER_MATCH' and not same_entity:need(rel.get('individual_partition') is True,I)
  need(x['var']==y['var'] or rel.get('component_partition') is True,I)
 est=rel.get('estimands');need(isinstance(est,list) and len(est)==2,I);need(est[0]==est[1])
 need(est[0] in ('collective','appearance','conditional','scenario'))
 for k in ('bound_x','bound_y','fixed_sum'):
  if k in rel:need(require_int(rel[k])>=0)
 return dec
def authenticate(o,request):
 objective(o)
 need(isinstance(request,dict),I)
 kind=request.get('kind');args=deepcopy(request.get('input'));need(isinstance(args,dict),I)
 same_objective(args['objective'],o)
 if kind=='MP':
  raw=mp.evaluate(**args)
  extra=decision(args['candidate'])
  src=args['source'];est='collective' if src.get('kind')=='CM' else src.get('estimand') if src.get('kind')=='fixture' else {'projection':'conditional','history':'appearance','scenario':'scenario','conditional':'conditional'}.get(src.get('field'))
  lineage=None
 elif kind=='CT':
  full=ct.dispatch(**args);branch=request.get('branch');need(branch in ('base','context'))
  raw=full['probability'][branch];est=full['base'].get('estimand') if branch=='base' else full['adjusted'].get('estimand')
  extra=decision(args['candidate']['probability'][branch]);lineage=full
 else:raise Reject(B)
 if raw['state'] in ST:return reject(raw['state'])|dict(raw=raw,lineage=lineage)
 need(raw.get('model') in ('MP-01','MP-02','MP-03','MP-04','MP-05'))
 need(est is not None,I)
 need(not raw['prop'] and est in ('collective','appearance','conditional','scenario'))
 same_objective(raw['objective'],o)
 need(raw['materialization_id']==mp.uid({k:v for k,v in raw.items() if k!='materialization_id'}))
 return dict(state=raw['state'],mean=raw['mean'],variance=raw['variance'],model=raw['model'],parameters=raw['parameters'],support=raw['support'],estimand=est,decision='EMIT' if raw['decision']==extra=='EMIT' else 'ABSTAIN',raw=raw,lineage=lineage)
def external_estimand(record,side,pair,relation):
 need(record is not None,I)
 need(record['state'] not in ST,record['state'])
 need(record.get('estimand') is not None,I)
 same_objective(record['raw']['objective'],pair[side])
 need(record['estimand']==relation['estimands'][0 if side=='x' else 1])
 return record['decision']
def restored(marg):
 model=marg['model'];p=marg['parameters'];d=dict(model=model,prop=False,mean=num(marg['mean']),variance=num(marg['variance']),support=marg['support'])
 if model in ('MP-01','MP-02'):d['parameters']={'mu':num(p['mu'])}|({'r':None if p['r'] is None else num(p['r'])} if model=='MP-02' else {})
 elif model=='MP-03':d['parameters']={'n':p['n'],'p':num(p['p'])}
 elif model=='MP-04':d['parameters']={'mass':{k:num(v) for k,v in p['mass'].items()}}
 else:d['parameters']={'components':[(num(w),restored(c)) for w,c in p['components']]}
 return d
def spend(b,n=1):b[0]-=n;need(b[0]>=0,I)
def finite(d,b):
 if not d['mean']:return {0:F(1)}
 p=d['parameters'];k=d['model']
 if k=='MP-03':
  n=p['n'];spend(b,n+1);return {i:v for i in range(n+1) if (v:=F(math.comb(n,i))*p['p']**i*(1-p['p'])**(n-i))}
 if k=='MP-04':spend(b,len(p['mass']));return {int(i):v for i,v in p['mass'].items() if v}
 if k=='MP-05':
  out={}
  for w,c in p['components']:
   law=finite(c,b)
   if law is None:return None
   for i,v in law.items():out[i]=out.get(i,F(0))+w*v
  return out
 return None
def limits(e):
 need(isinstance(e,dict));op=e.get('op');need(op in ('pmf','cdf','ge','range'))
 if op=='range':a,b=require_int(e['a']),require_int(e['b']);need(a<=b)
 elif op=='pmf':a=b=require_int(e['k'])
 elif op=='cdf':a,b=0,require_int(e['k'])
 else:a,b=require_int(e['k']),None
 return a,b
def hit(e,k):
 a,b=limits(e);return k>=a and (b is None or k<=b)
def intersect(a,b):
 lo,hi=limits(a);l,h=limits(b);lo=max(lo,l);ends=[v for v in (hi,h) if v is not None];hi=min(ends) if ends else None
 if hi is not None and hi<lo:return None
 return dict(op='ge',k=lo) if hi is None else dict(op='range',a=lo,b=hi)
def clip(lo,hi):
 need(lo<=hi and lo<=1 and hi>=0,I);return max(F(0),lo),min(F(1),hi)
def interval_event(d,e,b,tol):
 limits(e);spend(b)
 law=finite(d,b)
 if law is not None:
  v=F(sum(v for k,v in law.items() if hit(e,k)))
  with localcontext() as ctx:
   ctx.prec=90
   actual,err=mp.probability(d,e,b,mp.decimal(tol))
   need(abs(F(actual)-v)<=F(err)+F(1,10**75),I)
  return v,v
 with localcontext() as ctx:
  ctx.prec=90
  v,err=mp.probability(d,e,b,mp.decimal(tol))
  err+=abs(v)*D('1e-75')
  return clip(F(v-err),F(v+err))
def mul(a,b):return a[0]*b[0],a[1]*b[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,w):return a[0]*w,a[1]*w
def complement(a):return 1-a[1],1-a[0]
def div(a,b):
 if b[1]==0:raise Reject(N)
 need(b[0]>0,I);return clip(a[0]/b[1],a[1]/b[0])
def numeric(iv,dec,tol,**details):
 lo,hi=clip(*iv)
 if lo==hi:return dict(state='ZERO' if lo==0 else 'OBSERVED',value=lo,decision=dec,error='0',**details)
 center=(lo+hi)/2;v=float(center);need(v!=0 or hi==0,I)
 error=max(abs(F.from_float(v)-lo),abs(F.from_float(v)-hi))
 if error>tol:return reject(I)|dict(numeric_bounds=[lo,hi],**details)
 return dict(state='OBSERVED' if v else 'ZERO',value=v,error=str(error),decision=dec,numeric_bounds=[lo,hi],**details)
def structural(iv,dec,tol):
 lo,hi=clip(*iv)
 if lo==hi:return numeric((lo,hi),dec,tol,bounds=[lo,hi],interval_type='identification')
 return reject(I)|dict(bounds=[lo,hi],interval_type='identification')
def support(d,b):
 law=finite(d,b)
 if law is not None:return min(law),max(law)
 if d['model']=='MP-05':
  bounds=[support(c,b) for w,c in d['parameters']['components'] if w]
  return min(x[0] for x in bounds),None if any(x[1] is None for x in bounds) else max(x[1] for x in bounds)
 return d['support']
def fixed_sum_feasible(a,b,rel,budget):
 c=rel['fixed_sum']
 need(a['mean']+b['mean']==c)
 for d in (a,b):
  # The authenticated MP families either have a finite support or genuine
  # unbounded positive mass. No truncated table is used as a certificate.
  hi=d['support'][1];need(hi is not None and hi<=c)
 fx=finite(a,budget);fy=finite(b,budget)
 need(fx is not None and fy is not None,I)
 for law in (fx,fy):need(0<=min(law)<=max(law)<=c)
 need({c-k:w for k,w in fx.items()}==fy)
 for k in fx:joint_restriction(k,c-k,rel)
def equal_law(a,b,budget):
 x=finite(a,budget);y=finite(b,budget)
 if x is not None and y is not None:return x==y
 if a['model']==b['model'] and a['parameters']==b['parameters']:return True
 if a['mean']!=b['mean'] or a['variance']!=b['variance']:return False
 if x is not None or y is not None:
  if a['model'] in ('MP-01','MP-02') or b['model'] in ('MP-01','MP-02'):return False
 return None
def subset_certified(a,b,budget):
 x=finite(a,budget);y=finite(b,budget)
 if x is not None and y is not None:
  return all(sum(v for i,v in y.items() if i>=k)<=sum(v for i,v in x.items() if i>=k) for k in set(x)|set(y))
 if a['model']==b['model']=='MP-01':return a['mean']>=b['mean']
 if a['model']==b['model']=='MP-02' and a['parameters']['r']==b['parameters']['r']:return a['mean']>=b['mean']
 return None
def compatible_bounds(d,rel,side,b):
 key='bound_'+side
 if key in rel:
  lo,hi=support(d,b);need(hi is not None and hi<=rel[key])
def probability_bounds(a,b,q,kind,cert,dec,remaining,tol):
 op=q['op']
 if op=='marginal':
  need(q['axis'] in ('x','y'));return numeric(interval_event(a if q['axis']=='x' else b,q['event'],remaining,tol),dec,tol)
 need(op in ('and','or','conditional'),N if op in ('sum','pmf','table') else B)
 ex,ey=q['x'],q['y'];p=interval_event(a,ex,remaining,tol);r=interval_event(b,ey,remaining,tol)
 if kind=='SUBSET' and ex==ey and ex['op']=='ge':
  if r[0]>p[1]:return reject(B)|dict(relation_conflict=True)
  if cert is True:
   v=r if op=='and' else p if op=='or' else div(r,r)
   if op=='conditional' and r[0]>0:v=(F(1),F(1))
   return numeric(v,dec,tol,interval_type='structural equality')
 if kind=='IDENTICAL' and cert is True:
  both=intersect(ex,ey);j=interval_event(a,both,remaining,tol) if both else (F(0),F(0))
  if op=='and':return numeric(j,dec,tol,interval_type='structural equality')
  if op=='conditional':return numeric(div(j,r),dec,tol)
  return numeric(clip(p[0]+r[0]-j[1],p[1]+r[1]-j[0]),dec,tol)
 j=clip(max(0,p[0]+r[0]-1),min(p[1],r[1]))
 if op=='and':v=j
 elif op=='or':v=clip(max(p[0],r[0]),min(1,p[1]+r[1]))
 else:v=div(j,r)
 return structural(v,dec if cert is not None or kind=='ASSOCIATION' else 'ABSTAIN',tol)
def historical_select(o,rows,frame,sample):
 need(isinstance(rows,list),I)
 pool={};data=[];future=[];identities={}
 for r in rows:
  need(isinstance(r,dict))
  if r.get('available') and mp.mi.when(r['available'],o['cut'])==I:
   future.append(r.get('game'));continue
  if r.get('end') and m.utc(r['end'])>=m.utc(o['cut']):
   future.append(r.get('game'));continue
  need(r.get('available') and r.get('end') and r.get('source') and r.get('id'),I)
  mp.check_available(r,o);need(m.utc(r['end'])<=m.utc(r['available']))
  for k in ('team','var','unit','period','contract','league','season','mode'):
   need(r.get(k) is not None,I);need(r[k]==o[k])
  if o['unit']=='PLAYER_MATCH':
   for k in ('player','role','regime'):need(r.get(k)==o[k])
  need(r.get('convention')==sample['convention'])
  need(r['game'] in frame and r['game']!=o['game'] and r.get('rival') and r['rival']!=r['team'])
  need(r['id'] not in identities or identities[r['id']]==r['game']);identities[r['id']]=r['game']
  rev=require_int(r['revision']);need(rev>=1)
  key=(r['game'],rev);need(key not in pool or pool[key]==r)
  if key in pool:continue
  pool[key]=r;w=nonnegative(r.get('weight'))
  if w:
   need(decision(r) in ('EMIT','ABSTAIN'));v=require_int(r['value']);need(v>=0 and (v==0)==(r.get('state')=='ZERO') and r.get('state') in ('OBSERVED','ZERO'));st=r['state']
  else:v=None;st='ABSENT'
  data.append(m.obs(r['game'],v,r['end'],entity=o.get('player',o['team']),var=o['var'],unit=o['unit'],period=o['period'],mode=o['mode'],contract=o['contract'],avail=r['available'],rev=str(rev),order=rev,source=r['source'],f1='MATCH',state=st,meta={'weight':[r['weight'],r['available']]}))
 need(data,I)
 cfg=m.cfg(entity=o.get('player',o['team']),var=o['var'],unit=o['unit'],period=o['period'],mode=o['mode'],contract=o['contract'],cut=o['cut'],asof=o['asof'],frame_time=sample['available'],start=min(r['end'] for r in data),axis='MATCH',objective='MD:'+o['game'])
 if o['asof']=='RETROSPECTIVE':cfg['extract']=o['cut']
 u=m.universe(data,frame,cfg)
 cfg.update(weight='generic',factors=[{i:r['meta']['weight'] for i,r in u['data'].items()}],factor_time=max(r['available'] for r in pool.values()))
 material=m.sample(u,cfg)
 selected={i:pool[i,int(r['rev'])] for i,r in u['data'].items()}
 return selected,dict(future=future,coverage=material['coverage'],sample_id=material['sample_id'],config_id=material['config_id'])
def paired(pair,rel,c,policy):
 x,y=pair['x'],pair['y'];s=c.get('sample');dec=pair_proof(s,pair,rel['estimands'])
 frame=s.get('frame');need(isinstance(frame,list) and len(frame)==len(set(frame)) and x['game'] not in frame)
 need(s.get('convention'),I)
 a,ax=historical_select(x,s['rows']['x'],frame,s);b,bx=historical_select(y,s['rows']['y'],frame,s)
 missing=[k for k in frame if (k not in a or k not in b) and (k in a or k in b or k not in ax['future'] or k not in bx['future'])]
 if missing and not (policy and policy.get('common_sample') is True):raise PairedRejection(I,dict(exclusions=missing,selection=[ax,bx]))
 joint={};pairs=[];inactive=[];wts=[];decisions=[dec];kind=rel['kind']
 for k in frame:
  if k not in a or k not in b:continue
  r,t=a[k],b[k];w=nonnegative(r['weight']);need(w==nonnegative(t['weight']) and m.utc(r['end'])==m.utc(t['end']))
  if x['team']==y['team']:need(r['rival']==t['rival'])
  else:need(r['rival']==t['team'] and t['rival']==r['team'])
  pr=dict(id=k,x=r,y=t,weight=w)
  if not w:inactive.append(pr);continue
  vx,vy=r['value'],t['value']
  joint_restriction(vx,vy,rel)
  joint[vx,vy]=joint.get((vx,vy),F(0))+w;pairs.append(pr);wts.append(w);decisions.extend((decision(r),decision(t)))
 mass=sum(wts)
 if not mass:raise PairedRejection(N,dict(exclusions=missing,selection=[ax,bx],pairs=pairs,inactive=inactive,weight_mass=0))
 law={k:v/mass for k,v in joint.items()}
 mx=sum(i*w for (i,j),w in law.items());my=sum(j*w for (i,j),w in law.items())
 vx=sum((i-mx)**2*w for (i,j),w in law.items());vy=sum((j-my)**2*w for (i,j),w in law.items());cov=sum((i-mx)*(j-my)*w for (i,j),w in law.items())
 with localcontext() as ctx:
  ctx.prec=60;pearson=float(mp.decimal(cov)/(mp.decimal(vx*vy).sqrt())) if vx and vy else None
 moments=dict(mean_x=mx,mean_y=my,var_x=vx,var_y=vy,cov=cov,pearson=pearson,pearson_state='OBSERVED' if pearson is not None else N)
 if kind=='DISJOINT':moments.update(mean_sum=mx+my,var_sum=vx+vy+2*cov)
 dx={};dy={}
 for (i,j),w in law.items():dx[i]=dx.get(i,F(0))+w;dy[j]=dy.get(j,F(0))+w
 return law,dict(moments=moments,mass={f'{i},{j}':v for (i,j),v in law.items()},marginal_mass={'x':{str(k):v for k,v in dx.items()},'y':{str(k):v for k,v in dy.items()}},pairs=pairs,inactive=inactive,exclusions=missing,selection=[ax,bx],weight_mass=mass,ess=mass**2/sum(w*w for w in wts)),decisions
def joint_restriction(x,y,rel):
 kind=rel['kind']
 if kind=='IDENTICAL':need(x==y)
 if kind=='SUBSET':need(y<=x)
 if 'bound_x' in rel:need(x<=rel['bound_x'])
 if 'bound_y' in rel:need(y<=rel['bound_y'])
 if 'fixed_sum' in rel:need(x+y==rel['fixed_sum'])
def joint_query(law,q,rel,dec,remaining,tol):
 op=q['op'];spend(remaining,len(law))
 if op=='sum':
  need(rel['kind']=='DISJOINT',N);v=sum(w for (x,y),w in law.items() if hit(q['event'],x+y))
 elif op=='marginal':
  need(q['axis'] in ('x','y'));i=0 if q['axis']=='x' else 1;v=sum(w for k,w in law.items() if hit(q['event'],k[i]))
 elif op=='pmf':v=law.get((require_int(q['x']),require_int(q['y'])),F(0))
 elif op in ('and','or','conditional'):
  limits(q['x']);limits(q['y']);v=sum(w for (x,y),w in law.items() if (hit(q['x'],x) or hit(q['y'],y)) if op=='or') if op=='or' else sum(w for (x,y),w in law.items() if hit(q['x'],x) and hit(q['y'],y))
  if op=='conditional':
   den=sum(w for (x,y),w in law.items() if hit(q['y'],y));need(den>0,N);v/=den
 elif op=='table':
  ax,bx=q['x'];ay,by=q['y'];need(all(type(v) is int for v in (ax,bx,ay,by)) and ax<=bx and ay<=by)
  table={f'{x},{y}':w for (x,y),w in law.items() if ax<=x<=bx and ay<=y<=by};v=sum(table.values());return numeric((v,v),dec,tol,table=table,omitted=1-v)
 else:raise Reject(B)
 return numeric((F(v),F(v)),dec,tol)
def product_compatible(a,b,rel,budget):
 ax,bx=support(a,budget);ay,by=support(b,budget)
 if rel['kind']=='SUBSET':
  need(by is not None and by<=ax,B if by is None and ay is not None or by is not None and by>ax else I)
 if rel['kind']=='IDENTICAL':need(bx==ax==ay==by)
 if 'fixed_sum' in rel:need(bx==ax and by==ay and ax+ay==rel['fixed_sum'])
def product_query(a,b,q,rel,dec,budget,tol):
 op=q['op']
 if op in ('and','or','conditional'):
  p=interval_event(a,q['x'],budget,tol);r=interval_event(b,q['y'],budget,tol)
  if op=='and':v=mul(p,r)
  elif op=='or':v=(p[0]+r[0]-p[0]*r[0],p[1]+r[1]-p[1]*r[1])
  else:
   if r[1]==0:raise Reject(N)
   need(r[0]>0,I);v=p
 elif op=='pmf':v=mul(interval_event(a,dict(op='pmf',k=q['x']),budget,tol),interval_event(b,dict(op='pmf',k=q['y']),budget,tol))
 elif op=='marginal':
  need(q['axis'] in ('x','y'));v=interval_event(a if q['axis']=='x' else b,q['event'],budget,tol)
 elif op=='sum':
  need(rel['kind']=='DISJOINT',N)
  lo,hi=limits(q['event'])
  if hi is None:
   if lo<=0:return numeric((F(1),F(1)),dec,tol)
   v=convolution(a,b,0,lo-1,budget,tol);v=complement(v)
  else:v=convolution(a,b,max(lo,0),hi,budget,tol)
 elif op=='table':return table_query(lambda x,y:mul(interval_event(a,dict(op='pmf',k=x),budget,tol),interval_event(b,dict(op='pmf',k=y),budget,tol)),q,dec,budget,tol)
 else:raise Reject(B)
 return numeric(clip(*v),dec,tol)
def convolution(a,b,lo,hi,budget,tol):
 if hi<lo:return F(0),F(0)
 total=(F(0),F(0))
 for k in range(lo,hi+1):
  spend(budget)
  for i in range(k+1):
   spend(budget);total=add(total,mul(interval_event(a,dict(op='pmf',k=i),budget,tol),interval_event(b,dict(op='pmf',k=k-i),budget,tol)))
 return clip(*total)
def binomial_mass(n,k,p):
 if k<0 or k>n:return F(0)
 return F(math.comb(n,k))*p**k*(1-p)**(n-k)
def child_law(a,p,budget):
 mean=p*a['mean'];var=p*(1-p)*a['mean']+p*p*a['variance']
 base=dict(mean=mean,variance=var,prop=False,support=[0,0 if not mean else a['support'][1]])
 if not p:return base|dict(model='MP-01',parameters={'mu':F(0)})
 if a['model']=='MP-01':return base|dict(model='MP-01',parameters={'mu':mean})
 if a['model']=='MP-02':return base|dict(model='MP-02',parameters={'mu':mean,'r':a['parameters']['r']})
 if a['model']=='MP-03':return base|dict(model='MP-03',parameters={'n':a['parameters']['n'],'p':a['parameters']['p']*p})
 law=finite(a,budget);need(law is not None,I)
 result={}
 for x,w in law.items():
  spend(budget,x+1)
  for y in range(x+1):result[str(y)]=result.get(str(y),F(0))+w*binomial_mass(x,y,p)
 return base|dict(model='MP-04',parameters={'mass':result})
def hierarchy_pmf(a,p,x,y,budget,tol):
 require_int(x);require_int(y);spend(budget)
 if x<0 or y<0 or y>x:return F(0),F(0)
 spend(budget,x+1)
 return scale(interval_event(a,dict(op='pmf',k=x),budget,tol),binomial_mass(x,y,p))
def hierarchy_joint(a,p,q,budget,tol):
 op=q['op'];ex,ey=q['x'],q['y'];lo,hi=limits(ex);limits(ey)
 if op=='conditional' or op=='and':top=hi
 else:top=None
 if top is not None and top<0:return (F(0),F(0))
 upper=a['support'][1];tail=(F(0),F(0))
 if upper is not None:top=min(top,upper) if top is not None else upper
 if top is None:
  top=max(1,math.ceil(a['mean']))
  while True:
   tail=interval_event(a,dict(op='ge',k=top+1),budget,tol)
   if tail[1]<=tol/4:break
   top=2*top+1;spend(budget)
 total=(F(0),F(0))
 start=0 if op=='or' else max(0,lo)
 for x in range(start,top+1):
  spend(budget,x+1)
  if op!='or' and not hit(ex,x):continue
  prob=sum(binomial_mass(x,y,p) for y in range(x+1) if (hit(ex,x) or hit(ey,y)) if op=='or') if op=='or' else sum(binomial_mass(x,y,p) for y in range(x+1) if hit(ey,y))
  if prob:total=add(total,scale(interval_event(a,dict(op='pmf',k=x),budget,tol),prob))
 return clip(total[0],total[1]+tail[1])
def hierarchy_query(a,child,p,q,dec,budget,tol):
 op=q['op']
 if op=='pmf':v=hierarchy_pmf(a,p,q['x'],q['y'],budget,tol)
 elif op=='marginal':
  need(q['axis'] in ('x','y'));v=interval_event(a if q['axis']=='x' else child,q['event'],budget,tol)
 elif op in ('and','or','conditional'):
  v=hierarchy_joint(a,p,q,budget,tol)
  if op=='conditional':v=div(v,interval_event(child,q['y'],budget,tol))
 elif op=='sum':raise Reject(N)
 elif op=='table':return table_query(lambda x,y:hierarchy_pmf(a,p,x,y,budget,tol),q,dec,budget,tol)
 else:raise Reject(B)
 return numeric(v,dec,tol)
def table_query(fn,q,dec,budget,tol):
 ax,bx=q['x'];ay,by=q['y'];need(all(type(v) is int for v in (ax,bx,ay,by)) and ax<=bx and ay<=by)
 total=(F(0),F(0));table={}
 for x in range(ax,bx+1):
  for y in range(ay,by+1):
   spend(budget);v=fn(x,y);total=add(total,v);table[f'{x},{y}']=numeric(v,dec,tol)
 return numeric(clip(*total),dec,tol,table=table,omitted_bounds=complement(clip(*total)))
def run_query(q,fn):
 try:
  need(isinstance(q,dict));b=require_int(q.get('budget',20000));need(b>0);need(b<=1000000,I)
  tol=nonnegative(q.get('tolerance','1e-12'));need(tol>0);need(tol>=F(1,10**70),I)
  remaining=[b]
  out=fn(q,remaining,tol)
  return out|dict(query=q,operations=b-remaining[0],budget=b,tolerance=tol)
 except Reject as e:
  out=reject(status(e))|dict(query=q)
  if status(e)==I:out['numeric_bounds']=[0,1]
  return out
 except (OverflowError,DecimalException):return reject(I)|dict(query=q,numeric_bounds=[0,1])
 except (ValueError,TypeError,KeyError,ArithmeticError,AttributeError,IndexError):return reject(B)|dict(query=q)
def evaluate_dependency(pair,sources,relation,candidate,policy=None,queries=()):
 args=dict(pair=pair,sources=sources,relation=relation,candidate=candidate,policy=policy,queries=queries)
 marg={};out={}
 try:
  need(isinstance(pair,dict) and isinstance(sources,dict) and isinstance(candidate,dict))
  x,y=pair['x'],pair['y']
  for side,o in pair.items():
   if side in ('x','y') and side in sources:marg[side]=safe(authenticate,o,sources[side])
  dec=scope(pair,relation);cd=pair_proof(candidate,pair,relation['estimands']);kind=relation['kind'];model=candidate.get('model');need(model in ('MD-01','MD-02','MD-03','MD-04'))
  policy_decision(pair,policy,relation['estimands'])
  active=[dec,cd];budget=[20000];ds={}
  equality=candidate.get('require_equal') is True or relation.get('require_equal') is True
  for side,record in marg.items():
   if record['state'] not in ST:ds[side]=restored(record)
  if model!='MD-02':
   for side in ('x',) if model=='MD-04' else ('x','y'):
    active.append(external_estimand(marg.get(side),side,pair,relation))
    compatible_bounds(ds[side],relation,side,budget)
  if model=='MD-02':
   law,detail,decisions=paired(pair,relation,candidate,policy);active+=decisions
   if equality:
    need(marg,I)
    for side,record in marg.items():
     active.append(external_estimand(record,side,pair,relation))
     compatible_bounds(ds[side],relation,side,budget)
     expected={int(k):v for k,v in detail['marginal_mass'][side].items()}
     got=finite(ds[side],budget);need(got is not None,I);need(got==expected)
   final=authorized((x,y),policy,active)
   fn=lambda q,b,t:joint_query(law,q,relation,final,b,t)
  elif model=='MD-04':
   need(kind=='SUBSET',N);a=ds['x'];need(a['model']!='MP-05',N)
   bp=candidate.get('binomial');active.append(pair_proof(bp,pair));need(bp.get('authorized') is True and bp.get('estimands')==relation['estimands'],I)
   need(bp.get('p') is not None,I);p=nonnegative(bp['p']);need(p<=1)
   child=child_law(a,p,budget);compatible_bounds(child,relation,'y',budget)
   if 'fixed_sum' in relation:need(a['variance']==child['variance']==0 and a['mean']+child['mean']==relation['fixed_sum'])
   if equality:
    active.append(external_estimand(marg.get('y'),'y',pair,relation))
    compatible_bounds(ds['y'],relation,'y',budget)
    eq=equal_law(child,ds['y'],budget);need(eq is not None,I);need(eq)
   final=authorized((x,y),policy,active)
   detail=dict(moments=dict(mean_x=a['mean'],var_x=a['variance'],mean_y=child['mean'],var_y=child['variance'],cov=p*a['variance']),child=child,p=p)
   fn=lambda q,b,t:hierarchy_query(a,child,p,q,final,b,t)
  else:
   a,b=ds['x'],ds['y'];cert=True
   if model=='MD-01' and 'fixed_sum' in relation:fixed_sum_feasible(a,b,relation,budget)
   if kind=='IDENTICAL':cert=equal_law(a,b,budget);need(cert is not None,I);need(cert)
   if kind=='SUBSET':cert=subset_certified(a,b,budget);need(cert is not False)
   final=authorized((x,y),policy,active)
   detail=dict(moments=dict(mean_x=a['mean'],mean_y=b['mean'],var_x=a['variance'],var_y=b['variance']),compatibility=cert)
   if model=='MD-01':
    if cert is None:final='ABSTAIN'
    fn=lambda q,budget,t:probability_bounds(a,b,q,kind,cert,final,budget,t)
   else:
    hypothesis=candidate.get('independence')
    if hypothesis is None or hypothesis.get('authorized') is not True or hypothesis.get('independent') is not True:
     out['bounds_fallback']=[run_query(q,lambda q,b,t:probability_bounds(a,ds['y'],q,kind,cert,'ABSTAIN',b,t)) for q in queries]
     raise Reject(I)
    active.append(pair_proof(hypothesis,pair));need(hypothesis.get('estimands')==relation['estimands'],I)
    product_compatible(a,b,relation,budget)
    final=authorized((x,y),policy,active)
    detail['moments']['cov']=F(0)
    if kind=='DISJOINT':detail['moments'].update(mean_sum=a['mean']+b['mean'],var_sum=a['variance']+b['variance'])
    fn=lambda q,budget,t:product_query(a,b,q,relation,final,budget,t)
  need(isinstance(queries,(list,tuple)))
  computed=[run_query(q,fn) for q in queries]
  if any(t.get('relation_conflict') for t in computed):
   out.update(reject(B),model=model,**detail,queries=[reject(B)|dict(query=q,diagnostic=t) for q,t in zip(queries,computed)])
  else:
   if model=='MD-01' and not any(t['decision']=='EMIT' for t in computed):final='ABSTAIN'
   out.update(state='OBSERVED',decision=final,model=model,**detail,queries=computed)
 except Reject as e:out.update(reject(status(e)));out.update(e.detail if isinstance(e,PairedRejection) else {});out['queries']=[reject(status(e))|dict(query=q) for q in queries] if isinstance(queries,(list,tuple)) else []
 except (OverflowError,DecimalException):out.update(reject(I));out['queries']=[]
 except (ValueError,TypeError,KeyError,ArithmeticError,AttributeError,IndexError,StopIteration):out.update(reject(B));out['queries']=[]
 return seal(out|dict(pair=pair,marginals=marg,relation=relation,candidate=candidate,limits=['synthetic only','bivariate marginal evidence']),args)
class Facade:
 def __init__(self):self.cache={}
 def evaluate(self,**args):
  key=mp.uid(args)
  if key not in self.cache:self.cache[key]=evaluate_dependency(**args)
  return deepcopy(self.cache[key])

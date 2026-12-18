"""Marginal synthetic distributions; explicit sources, no fitted parameters."""
from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
from decimal import Decimal as D, localcontext, DecimalException
import hashlib,json,math
import individual as mi
rf=mi.rf
BAD,INC,NA='INVALID','INCOMPLETE','NOT_APPLICABLE'
STAT=(BAD,INC,NA)
KEYS=('team','rival','game','player','league','season','var','period','unit','mode','contract','role','regime','home','cut','asof','start')
def canonical(x):
 return json.dumps(mi.clean(x),sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False)
def uid(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
class Rejection(Exception):pass
def need(ok,state=BAD):
 if not ok:raise Rejection(state)
def num(x):
 need(type(x) in (int,float,str,F) and not isinstance(x,bool))
 if type(x)==float:need(math.isfinite(x))
 return F(str(x))
def nonnegative(x):
 v=num(x);need(v>=0);return v
def integer(x):
 need(type(x)==int);return x
def same_context_value(key,a,b):
 if key in ('start','cut'):return rf.m.utc(a)==rf.m.utc(b)
 return a==b
def check_context(q,o,historical=False):
 keys=KEYS
 if historical:
  keys=tuple(k for k in keys if k not in ('game','start','home','rival','cut'))
  if 'game' in q:need(isinstance(q['game'],str) and q['game'] and q['game']!=o['game'])
 c=rf.cat[o['var']]
 need(all(k in o and same_context_value(k,q[k],o[k]) for k in keys if k in q and k!='unit'))
 if 'unit' in q:need(q['unit'] in (o['unit'],c['unidad']))
 if 'scale' in q:need(q['scale'] in (c['unidad'],'equipo-encuentro' if o['unit']=='TEAM_MATCH' else 'jugador-encuentro'))
 if 'contract_version' in q:need(q['contract_version']==o['contract'])
 for k in ('nature','naturaleza'):
  if k in q:need(q[k]==c['naturaleza'])
def check_available(q,o):
 need(q.get('available') is not None,INC)
 status=mi.when(q['available'],o['cut']);need(not status,status)
def proof(q,o,historical=False):
 need(isinstance(q,dict))
 check_available(q,o)
 check_context(q,o,historical)
 need(q.get('source') and q.get('revision') is not None,INC)
 need(type(q['revision']) in (int,str) and bool(q['revision']))
def objective(o):
 need(isinstance(o,dict))
 required='team rival game league season var period unit mode contract asof start cut'.split()
 need(all(o.get(k) for k in required),INC)
 need(all(isinstance(o[k],str) for k in required) and type(o.get('home')) is bool)
 need(o['team']!=o['rival'] and rf.m.utc(o['cut'])<rf.m.utc(o['start']))
 need(o['asof'] in ('AS_KNOWN','RETROSPECTIVE','UNVERIFIED') and o['mode']=='original')
 need(not any(k in o for k in ('score','actual','events','minutes','lineup')))
 c=rf.cat.get(o['var']);need(c is not None)
 need(c['version']==o['contract'] and o['period'] in c['periodos'])
 need(o['unit'] in ('TEAM_MATCH','PLAYER_MATCH'))
 if o['unit']=='PLAYER_MATCH':
  need(all(isinstance(o.get(k),str) and o[k] for k in ('player','role','regime')),INC)
  need(o['regime'] in ('S','B','ALL'))
 need(('jugador-encuentro' if o['unit']=='PLAYER_MATCH' else 'equipo-encuentro') in c['observacion'],NA)
 return c
def applicable(o,c,model):
 need(model in ('MP-01','MP-02','MP-03','MP-04','MP-05'))
 nature=c['naturaleza']
 need(not o['var'].startswith('EXP-') and nature in ('conteo','proporción'),NA)
 if nature=='proporción':
  need(o['var']!='DIS-07' and model in ('MP-03','MP-05'),NA)
 return nature=='proporción'
def source(q,o,c):
 proof(q,o)
 kind=q.get('kind');out=None
 if kind=='fixture':
  need(q.get('fixture_id') and q.get('model_id') and q.get('version') and q.get('estimand'),INC)
  need(q['estimand'] in ('appearance','scenario','conditional','collective'))
  item=q
 elif kind=='CM':
  args=q['input'];target=args['o']
  need(all(same_context_value(k,target.get(k),o[k]) for k in KEYS if k in o))
  need(target.get('scale')=='equipo-encuentro')
  out=rf.direct(**args);need(isinstance(out,dict),out if isinstance(out,str) else BAD)
  item=next(r for r in out['results'] if r['model_id']==q['model_id'])
 elif kind=='MI':
  args=q['input'];target=args['objective'];need(set(target)==set(o) and all(same_context_value(k,target[k],o[k]) for k in o))
  need(q.get('field') in ('history','projection','contribution','adjusted','regularized','scenario','conditional','blend'),NA)
  out=mi.estimate_individual(**args);item=out['results'][q['field']]
 else:raise Rejection(INC)
 need(item.get('state') in ('OBSERVED','ZERO'),item.get('state') if item.get('state') in STAT else INC)
 if kind=='fixture':
  need(c['unidad'] in (item.get('unit'),item.get('scale')))
 else:
  need(item.get('unit')==c['unidad'])
  if 'scale' in item:need(item['scale']==('equipo-encuentro' if o['unit']=='TEAM_MATCH' else 'jugador-encuentro'))
  if 'state' in q:need(q['state']==item['state'])

 d=item.get('decision');d=d[0] if isinstance(d,list) else d
 need(d in ('EMIT','ABSTAIN'))
 if 'decision' in q:
  need(q['decision'] in ('EMIT','ABSTAIN'))
  if q['decision']=='ABSTAIN':d='ABSTAIN'
 need(item.get('value') is not None,INC)
 value=nonnegative(item['value'])
 need((value==0)==(item['state']=='ZERO'))
 return value,d,dict(kind=kind,record=item,producer=out,accreditation=q)
def distribution(o,c,q,mu,prop,linked=False):
 proof(q,o);model=q['model'];need(q.get('hypothesis') is True,INC)
 bound=q.get('bound')
 if bound is not None:need(integer(bound)>=0)
 d=dict(model=model,mean=mu,prop=prop,parameters={},support=[0,None])
 if prop:need(mu<=1)
 if model=='MP-01':
  need(bound is None or mu==0,NA);d.update(variance=mu,parameters={'mu':mu})
 elif model=='MP-02':
  r=q.get('r')
  if r is not None:r=num(r);need(r>0)
  if mu:need(r is not None,INC)
  need(bound is None or mu==0,NA)
  d.update(variance=mu+mu*mu/r if mu else F(0),parameters={'mu':mu,'r':r})
 elif model=='MP-03':
  n=q.get('n');need(n is not None and q.get('fixed') is True,INC);need(integer(n)>=0)
  p=q.get('p')
  if p is not None:p=nonnegative(p);need(p<=1)
  if prop:
   need(n>0,NA)
   basis=q.get('basis');need(isinstance(basis,dict),INC)
   check_available(basis,o);check_context(basis,o)
   expected=('GK-01','GK-03') if o['var']=='GK-06' else ('DIS-02','DIS-01')
   need(basis.get('eligible') is True and all(basis.get(k) for k in ('numerator','denominator')),INC)
   need((basis['numerator'],basis['denominator'])==expected)
  if n:need(p is not None,INC)
  else:p=F(0) if p is None else p
  need(mu==(p if prop else n*p))
  high=1 if prop else n if p else 0
  need(bound is None or high<=bound,NA)
  d.update(variance=p*(1-p)/n if prop else n*p*(1-p),parameters={'n':n,'p':p},support=[(1 if prop else n) if p==1 and n else 0,high])
 elif model=='MP-04':
  rows=q.get('rows');need(isinstance(rows,list),INC);mass={};ids=set();excluded=[]
  for row in rows:
   need(isinstance(row,dict))
   # Exclude an unequivocally future revision or historical encounter before
   # inspecting values, weights, identities or unit metadata.
   if row.get('available') and mi.when(row['available'],o['cut'])==INC:
    excluded.append(row.get('id'));continue
   if row.get('end') is not None:
    if rf.m.utc(row['end'])>=rf.m.utc(o['cut']):
     excluded.append(row.get('id'));continue
   elif row.get('source')!='synthetic':raise Rejection(INC)
   proof(row,o,historical=True)
   if row.get('end') is not None:need(rf.m.utc(row['end'])<=rf.m.utc(row['available']))
   need(row.get('id') and row['id'] not in ids);ids.add(row['id'])
   w=nonnegative(row.get('w'));x=integer(row.get('x'));need(x>=0)
   if w:mass[x]=mass.get(x,F(0))+w
  total=sum(mass.values());need(total>0,INC)
  mass={str(k):v/total for k,v in sorted(mass.items())}
  need(sum(int(k)*v for k,v in mass.items())==mu)
  high=max(map(int,mass));need(bound is None or high<=bound,NA)
  d.update(variance=sum((int(k)-mu)**2*v for k,v in mass.items()),parameters={'mass':mass,'ids':sorted(ids),'excluded':excluded,'weight_sum':total},support=[min(map(int,mass)),high])
 else:
  parts=q.get('parts');need(isinstance(parts,list) and parts,INC)
  participation=q.get('exclusive') is True and q.get('complete') is True
  generic=q.get('combination_authorized') is True
  need(participation or generic,INC)
  if generic:need(not q.get('conditional'))
  else:need(o['unit']=='PLAYER_MATCH')
  ids=[p.get('id') for p in parts];need(all(ids) and len(set(ids))==len(ids))
  weights=[nonnegative(p.get('weight')) for p in parts];need(sum(weights)==1)
  mixture=[];pa=F(0);active=[];abstentions=[]
  for part,w in zip(parts,weights):
   if not w:continue
   proof(part,o);z=part.get('z')
   if generic:
    need(z is None)
    need(part.get('estimand')==q.get('estimand') and bool(q.get('estimand')),INC);z='S'
   else:
    need(z!='Q' and z is not None,INC);need(z in ('S','B','U','N'))
    if 'estimand' in part:need(part['estimand'] in ('conditional','appearance'))
    elif not linked:raise Rejection(INC)
   if not linked:
    need(part.get('scale') is not None,INC)
   state=part.get('state')
   if state is None and linked:
    state='ZERO' if z in ('U','N') or (part.get('mean') is not None and num(part['mean'])==0) else 'OBSERVED'
   if not (prop and z in ('U','N') and state==NA):
    need(state in ('OBSERVED','ZERO'),state if state in STAT else INC if state is None else BAD)
   decision=part.get('decision','EMIT' if linked else None)
   need(decision in ('EMIT','ABSTAIN'),INC if decision is None else BAD)
   if decision=='ABSTAIN':abstentions.append(part['id'])
   if z in ('U','N'):
    if prop:
     need(part.get('mean') is None)
     need(state in (NA,'ZERO'))
     if q.get('conditional'):continue
     raise Rejection(NA)
    need(state=='ZERO' and (part.get('mean') is None or num(part['mean'])==0))
    if q.get('conditional'):continue
    need(not prop,NA);need(q.get('structural') is True,INC)
    child=dict(model='MP-01',mean=F(0),variance=F(0),prop=False,parameters={'mu':F(0)},support=[0,0])
   else:
    pa+=w;need(part.get('mean') is not None,INC)
    need((num(part['mean'])==0)==(state=='ZERO'))
    need(part.get('model') in ('MP-01','MP-02','MP-03','MP-04'))
    applicable(o,c,part['model'])
    child=distribution(o,c,part,nonnegative(part['mean']),prop)
   mixture.append((w,child));active.append(part['id'])
  if q.get('conditional'):need(pa>0,NA);mixture=[(w/pa,x) for w,x in mixture]
  need(sum(w*x['mean'] for w,x in mixture)==mu)
  highs=[x['support'][1] for _,x in mixture];high=None if None in highs else max(highs)
  need(bound is None or high is not None and high<=bound,NA)
  d.update(variance=sum(w*(x['variance']+(x['mean']-mu)**2) for w,x in mixture),parameters={'components':mixture,'appearance':pa,'active':active,'abstentions':abstentions},support=[0,high])
 if mu==0 and not prop:d['support']=[0,0]
 return d

def decimal(x):return D(x.numerator)/D(x.denominator)
def limits(query,prop,n=None):
 op=query.get('op');need(op in ('pmf','cdf','ge','range','table'))
 def threshold(k):
  if not prop:return F(integer(k))
  v=num(k);need(0<=v<=1);return v*n
 if op in ('range','table'):
  a,b=threshold(query['a']),threshold(query['b']);need(a<=b)
 elif op=='pmf':a=b=threshold(query['k'])
 elif op=='cdf':a=F(0);b=threshold(query['k'])
 else:a=threshold(query['k']);b=None
 return math.ceil(a),None if b is None else math.floor(b)
def probability(d,q,budget,tol):
 """Decimal recurrence with geometric remainder bound for unbounded tails."""
 if d['model']=='MP-05':
  values=[(w,probability(child,q,budget,tol)) for w,child in d['parameters']['components']]
  return sum(decimal(w)*v for w,(v,e) in values),sum(decimal(w)*e for w,(v,e) in values)
 p=d['parameters'];n=p.get('n');lo,hi=limits(q,d['prop'],n)
 lo=max(0,lo)
 if d['model']=='MP-04':
  return decimal(sum(v for k,v in p['mass'].items() if int(k)>=lo and (hi is None or int(k)<=hi))),D(0)
 if d['model']=='MP-03':
  hi=n if hi is None else min(hi,n)
  if lo>hi:return D(0),D(0)
  budget[0]-=hi-lo+1+n;need(budget[0]>=0,INC)
  v=p['p'];return decimal(sum(F(math.comb(n,k))*v**k*(1-v)**(n-k) for k in range(lo,hi+1))),D(0)
 if hi is not None and hi<lo:return D(0),D(0)
 mu=decimal(p['mu'])
 if not mu:return (D(1) if lo==0 else D(0)),D(0)
 relative_error=D(0)
 if d['model']=='MP-01':
  mass=(-mu).exp()
  def ratio(k):return mu/D(k+1)
  def bound_ratio(k):return ratio(k)
 else:
  r=decimal(p['r']);x=mu/r;failure=mu/(r+mu)
  if x<=D('0.125'):
   # r*log(1+x) = mu*(1 - x/2 + x**2/3 - ...).
   # Scaling by mu before accumulation avoids cancellation even for r=1e100.
   term=D(1);series=term;j=1
   while True:
    term=-term*x*D(j)/D(j+1);j+=1
    budget[0]-=1;need(budget[0]>=0,INC)
    if abs(term)<=D('1e-83'):break
    series+=term
   log_mass=-mu*series
   log_error=abs(mu)*(abs(term)+D('1e-80'))
  else:
   log_mass=-r*(1+x).ln()
   log_error=abs(log_mass)*D('1e-80')
  # Account for the absolute log error after exponentiation. A large
  # amplification cannot be certified at the active precision.
  need(log_error<D('0.01'),INC)
  relative_error=2*log_error
  mass=log_mass.exp()
  def ratio(k):return (D(k)+r)/D(k+1)*failure
  def bound_ratio(k):return max(failure,ratio(k))
 need(mass>0,INC)
 total=D(0);k=0;tail=D(0)
 while True:
  budget[0]-=1;need(budget[0]>=0,INC)
  if k>=lo:total+=mass
  if hi is not None and k>=hi:break
  if hi is None and k>=lo:
   rr=bound_ratio(k)*(1+D('1e-80'))
   if rr<1:
    tail=mass*rr/(1-rr)
    if tail<=min(tol/10,total*D('1e-12')):break
  mass*=ratio(k);need(mass>0,INC);k+=1
 return total,tail+(abs(total)+tail)*(relative_error+D(k+1)*D('1e-80'))
def query(d,q,decision):
 try:
  need(isinstance(q,dict));budget=q.get('budget',20000);need(integer(budget)>0)
  tol=nonnegative(q.get('tolerance','1e-12'));need(tol>0)
  need(budget<=1000000 and tol>=F(1,10**70),INC)
  with localcontext() as ctx:
   ctx.prec=90
   remaining=[budget]
   v,err=probability(d,q,remaining,decimal(tol))
   # Conservative decimal arithmetic allowance for the supported operation budget.
   err+=abs(v)*D('1e-75')
   need(err<=decimal(tol) and 0<=v<=1+err,INC)
   if v>1:
    err+=v-1;v=D(1)
   val=float(v);need(math.isfinite(val) and (val!=0 or v==0),INC)
   rounding=abs(D.from_float(val)-v);err+=rounding
   need(err<=decimal(tol),INC)
   result=dict(state='ZERO' if val==0 else 'OBSERVED',value=val,decision=decision,error=str(err),tolerance=str(tol),operations=budget-remaining[0],query=q)
   if q['op']=='table':
    # Table carries explicit omitted mass and rows, never rescales.
    if d['prop']:
     a,b=num(q['a']),num(q['b'])
     def grids(item):
      if item['model']=='MP-03':
       n=item['parameters']['n'];need(n<=remaining[0],INC)
       return {F(k,n) for k in range(math.ceil(a*n),math.floor(b*n)+1)}
      return set().union(*(grids(child) for _,child in item['parameters']['components']))
     points=sorted(grids(d))
    else:
     a,b=integer(q['a']),integer(q['b']);need(b-a+1<=remaining[0],INC)
     points=range(a,b+1)
    rows=[]
    for k in points:
     label=str(k) if d['prop'] else k
     mass,tail=probability(d,dict(op='pmf',k=label),remaining,decimal(tol))
     need(float(mass)!=0 or mass==0,INC)
     rows.append([label,float(mass)])
    result.update(table=rows,omitted=float(1-v),operations=budget-remaining[0])
   return result
 except Rejection as e:return rejected(str(e))|{'query':q}
 except (DecimalException,OverflowError):return rejected(INC)|{'query':q}
 except (TypeError,ValueError,KeyError,ArithmeticError,AttributeError):return rejected(BAD)|{'query':q}
def rejected(status):
 return dict(state=status,value=None,decision='ABSTAIN',cause=status)
def construct(objective_data,source_data,candidate,policy=None,queries=()):
 args=dict(objective=objective_data,source=source_data,candidate=candidate,policy=policy,queries=queries)
 try:
  o=objective_data;c=objective(o)
  need(isinstance(candidate,dict));model=candidate.get('model');prop=applicable(o,c,model)
  if policy is not None:need(isinstance(policy,dict) and type(policy.get('synthetic')) is bool)
  proof(candidate,o)
  mu,decision,origin=source(source_data,o,c)
  if model=='MP-05' and origin['kind']=='fixture' and candidate.get('combination_authorized'):
   need(candidate.get('estimand')==source_data.get('estimand'))
  if model=='MP-05' and origin['kind']=='MI':
   producer=origin['producer']
   need(source_data['field']==('conditional' if candidate.get('conditional') else 'scenario'))
   profile=producer['diagnostic'].get('scenario_profile',{})
   active={p['id']:p for p in candidate['parts'] if nonnegative(p['weight'])}
   expected={k:v for k,v in profile.items() if isinstance(v,dict)}
   need(set(active)==set(expected))
   for k,part in active.items():
    proof(part,o)
    record=expected[k]
    need(part['z']==record['z'] and num(part['weight'])==num(record['p']))
    if part['z'] in ('S','B'):need(part.get('mean') is not None and num(part['mean'])==num(record['value']))
  d=distribution(o,c,candidate,mu,prop,linked=origin['kind']=='MI')
  if d['parameters'].get('abstentions'):decision='ABSTAIN'
  dec='EMIT' if decision=='EMIT' and policy and policy['synthetic'] and o['asof']=='AS_KNOWN' else 'ABSTAIN'
  result=dict(state='ZERO' if mu==0 else 'OBSERVED',value=mu,decision=dec,cause='synthetic policy' if dec=='EMIT' else 'source or policy',origin=origin,**d)
  need(isinstance(queries,(list,tuple)))
  result['queries']=[query(d,q,dec) for q in queries]
 except Rejection as e:result=rejected(str(e))|{'queries':[]}
 except (ValueError,TypeError,KeyError,ArithmeticError,AttributeError,IndexError,StopIteration):result=rejected(BAD)|{'queries':[]}
 if result['state'] in STAT and isinstance(queries,(list,tuple)):
  result['queries']=[rejected(result['state'])|{'query':q} for q in queries]
 out=mi.clean(result|dict(candidate_id=candidate.get('model') if isinstance(candidate,dict) else None,objective=objective_data,inputs=args,version='1.0.0',implementation='MET-01.8-RF',nature='synthetic marginal candidate',config_id=uid(args)))
 out['materialization_id']=uid(out);return out
def evaluate(objective,source,candidate,policy=None,queries=()):
 return construct(objective,source,candidate,policy,queries)
class Facade:
 def __init__(self):self.cache={}
 def evaluate(self,**args):
  key=uid(args)
  if key not in self.cache:self.cache[key]=evaluate(**args)
  return deepcopy(self.cache[key])

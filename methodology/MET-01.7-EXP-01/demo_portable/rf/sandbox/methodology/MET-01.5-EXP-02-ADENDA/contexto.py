from motor import *
def events(rows,context,h,reentry=False):
 if not num(h) or len(context)!=4 or not all(context):return B
 seen={};entered={};left=set();last={}
 for r in rows:
  if not all(r.get(k) for k in ('out','in','rev')) or not num(r.get('entry')):return B
  if r['context']!=context or r['out']==r['in'] or not num(r['time']) or not r['entry']<=r['time']<=h or r['z']!='B':return B
  key=r.get('id') or (r['out'],r['in'],r['time'])
  if key in seen and seen[key]!=r:return B
  seen[key]=r
 ordered=sorted(seen.values(),key=lambda r:(r['time'],r['out'],r['in']))
 for r in ordered:
  a,b,t=r['out'],r['in'],r['time']
  if a in left or a in entered and (entered[a]!=r['entry'] or entered[a]>=t):return B
  if b in entered or b in left or r['return']:
   if not reentry or b not in left or last[b]>=t:return B
  left.add(a);last[a]=t
  left.discard(b);entered[b]=t
 return ordered
def stay(t,how,reason=None,start=0,h=90):
 if not num(t) or not 0<=start<=t<=h or how=='MATCH_END' and t!=h:return B
 code=dict(MATCH_END=0,SUBSTITUTED=1,DISMISSED=2,OTHER_EXIT=3,UNKNOWN_EXIT='UNKNOWN')[how]
 return dict(duration=t-start,event=code,mechanism=how,reason=reason,censored=code==0 if code!='UNKNOWN' else None)
def role(r,cut,target):
 try:return _role(r,cut,target)
 except (ValueError,TypeError,KeyError):return False
def _role(r,cut,target):
 v=r.get('roles',{})
 return bool(v and r.get('version') and r.get('evidence') and target not in r['events'] and m.utc(r['available'])<=m.utc(cut) and m.utc(r['from'])<=m.utc(cut)<=m.utc(r['until']) and all(num(i) and i<=1 for i in v.values()) and (not r.get('exclusive') or isclose(sum(v.values()),1,abs_tol=1e-12,rel_tol=1e-12)))
def compare(r,name,cut,target,relevant=True):
 if not relevant:return NA
 if not role(r,cut,target):return 'UNKNOWN'
 return m.logic('AND',['MATCH','MATCH' if name in r['roles'] else 'NO_MATCH'])
from decimal import Decimal
def decimal_fraction(x):
 if isinstance(x,Decimal):
  if not x.is_finite():raise ValueError
  return F(x)
 if not num(x):raise ValueError
 return F(str(x))
def mix(rows):
 original=list(rows)
 try:rows=[(z,decimal_fraction(p),decimal_fraction(t)) for z,p,t in original]
 except (ValueError,TypeError):return B
 residual=sum(p for z,p,t in rows)-1
 if not rows or any(z not in ('S','B','N') or not num(p) or not num(t) or z=='N' and t for z,p,t in rows) or not isclose(sum(p for z,p,t in rows),1,abs_tol=1e-12,rel_tol=1e-12):return B
 mass=Counter();groups={}
 for z,p,t in rows:
  if p:mass[t]+=F(p);groups.setdefault(z,[]).append((F(p),t))
 mean=sum(p*t for t,p in mass.items());second=sum(p*t*t for t,p in mass.items())
 var=second-mean**2
 if var<0:
  if not residual or -var>abs(residual)*second:return B
  var=F(0)
 pa=sum(F(p) for z,p,t in rows if z!='N')
 cdf={t:sum(p for i,p in mass.items() if i<=t) for t in sorted(mass)}
 within=between=0
 for line in groups.values():
  mu=sum(p*t for p,t in line)/sum(p for p,t in line)
  within+=sum(p*(t-mu)**2 for p,t in line)
  between+=sum(p for p,t in line)*(mu-mean)**2
 return dict(raw_variance=second-mean**2,original=original,residual=residual,values=[mean,second,var,sqrt(var),pa,div(mean,pa)],mass=mass,cdf=cdf,within=within,between=between)
def quant(d,p):
 try:p=decimal_fraction(p)
 except (ValueError,TypeError):return B
 if not 0<=p<=1 or not isinstance(d,dict) or not d.get('cdf'):return B
 maximum=max(d['cdf'])
 if p==1:return maximum
 return next((t for t,v in d['cdf'].items() if v>=p),maximum)
def joint(rows):
 if mix([(z,p,t) for z,p,t,r in rows])==B or not all(num(r) for z,p,t,r in rows):return B
 rows=[(z,decimal_fraction(p),decimal_fraction(t),decimal_fraction(r)) for z,p,t,r in rows]
 product=sum(p*t for z,p,t,r in rows)*sum(p*r for z,p,t,r in rows)
 cross=sum(p*r*t for z,p,t,r in rows)
 return [div(cross,90),div(product,90),cross-product]
settlements='WIN LOSS PUSH VOID NOT_APPLICABLE UNRESOLVED'.split()
def commercial(real,rule,day):
 if not rule.get('evidence') or rule['version']!=1 or not rule['start']<=day<=rule['end'] or not rule['compatible'] or rule['operator']!='synthetic' or rule['market']!='OFF-01' or not rule['eligible'] or rule['action']!='sum' or len(real)!=2 or any(type(x)!=int or x<0 for x in real):return 'UNRESOLVED'
 return dict(mode='SYNTHETIC_COMMERCIAL',value=sum(real),rule=rule,settlement='UNRESOLVED')

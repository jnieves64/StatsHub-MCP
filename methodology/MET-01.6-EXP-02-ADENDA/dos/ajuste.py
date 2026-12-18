import math
from transporte import I,B,m,known,cut,cat
def solve(A,b):
 a=[list(map(float,row))+[float(y)] for row,y in zip(A,b)]
 for i in range(len(b)):
  j=max(range(i,len(b)),key=lambda k:abs(a[k][i]))
  a[i],a[j]=a[j],a[i]
  if abs(a[i][i])<1e-13:return None
  a[i]=[v/a[i][i] for v in a[i]]
  for j in range(len(b)):
   if j!=i:a[j]=[x-a[j][i]*z for x,z in zip(a[j],a[i])]
 return [v[-1] for v in a]
def link(t,binomial=False):
 if not math.isfinite(t):raise ArithmeticError
 if binomial:
  z=math.exp(-abs(t))
  p=1/(1+z) if t>=0 else z/(1+z)
  if not 0<p<1:raise ArithmeticError
  return p
 y=math.exp(t)
 if not y or not math.isfinite(y):raise ArithmeticError
 return y
def coefficient(k,t,source,available,e=1,limit=cut,proof=None):
 if k not in cat or 'equipo-encuentro' not in cat[k]['observacion']:return B
 if t is None or e is None:return I
 if not isinstance(proof,dict) or not all(proof.get(x) for x in ('source','version','unit','convention','scale','id','time','schema','link')):return I
 if m.utc(proof['time'])>m.utc(limit):return I
 prop=cat[k]['naturaleza']=='proporción'
 if proof['version']!='v1' or proof['scale']!=cat[k]['unidad'] or proof['unit']!='encuentro' or proof['convention']!='REG' or proof['schema']!='intercept' or proof['link']!=('logit' if prop else 'log'):return B
 if prop and e!=1:return B
 if prop and (not proof.get('base') or not proof.get('eligible')):return I
 if not source or not available or m.utc(available)>m.utc(limit):return I
 if k not in cat or not all(type(x) in (float,int) and math.isfinite(x) for x in (t,e)) or e<=0:return B
 try:
  mu=(1 if prop else e)*link(t,cat[k]['naturaleza']=='proporción')
  return mu if mu>0 and math.isfinite(mu) else I
 except ArithmeticError:return I
def fit(X,y,offset,weights,ids,binomial=False,edges=None):
 try:return optimize(X,y,offset,weights,ids,binomial,edges)
 except (ArithmeticError,ValueError):return I
def optimize(X,y,e,w,ids,binom,edges):
 n=len(X)
 if not n or not len(ids)==len(set(ids))==len(y)==len(e)==len(w)==n:return B
 p=len(X[0])
 if not p or any(len(row)!=p or row[0]!=1 for row in X):return B
 if any(type(t) not in (float,int) or not math.isfinite(t) for t in [*w,*e,*sum(X,[])]):return B
 if any(type(a)!=int or a<0 or b<=0 or c<0 or binom and (a>b or type(b)!=int) for a,b,c in zip(y,e,w)):return B
 if not sum(w):return I
 if edges:
  if len(edges)!=n:return B
  active=[set(x) for x,z in zip(edges,w) if z];seen=active[0].copy()
  for _ in active:
   for edge in active:
    if edge&seen:seen.update(edge)
  if seen!=set.union(*active):return B
 def gram(weights):return [[sum(t*r[j]*r[k] for t,r in zip(weights,X)) for k in range(p)] for j in range(p)]
 beta=[0.]*p
 if solve(gram(w),beta) is None:return B
 if not any(a*c for a,c in zip(y,w)) or binom and not any((b-a)*c for a,b,c in zip(y,e,w)):return I
 def stats(beta):
  loss=0;means=[];g=[0.]*p;cur=[]
  for row,a,b,c in zip(X,y,e,w):
   t=sum(l*r for l,r in zip(row,beta));v=link(t,binom)
   mu=b*v
   loss+=c*((b*(max(0,t)+math.log1p(math.exp(-abs(t)))) if binom else mu)-a*t)
   cur.append(c*mu*(1-v if binom else 1))
   means.append(v if binom else mu)
   for j in range(p):g[j]+=c*(mu-a)*row[j]
  if not all(map(math.isfinite,[loss,*g,*cur])):raise ArithmeticError
  return loss,g,cur,means
 for i in range(201):
  loss,g,cur,means=stats(beta)
  norm=max(map(abs,g))
  step=solve(gram(cur),g)
  if step is None:return I
  if norm<=1e-8 and max(map(abs,step))<=1e-8:
   return dict(model='CM-04',version='1.0',rank=p,beta=beta,means=means,gradient=norm,iterations=i,loss=loss,converged=True,ids=ids,design=X,observed=y,offset=e,weights=w,link='logit' if binom else 'log',schema='intercepto y contrastes suma cero',penalty=0)
  if i==200:break
  for j in range(45):
   candidate=[x-z*2**(-j) for x,z in zip(beta,step)]
   try:new=stats(candidate)[0]
   except ArithmeticError:continue
   if new<=loss:beta=candidate;break
  else:return I
 return I

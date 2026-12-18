"""Núcleo para series ya compatibles. Las salidas racionales son exactas."""
from fractions import Fraction as F
from math import sqrt,isfinite,ceil,isqrt
from collections import Counter
import operator
NA='NOT_APPLICABLE'
BAD='INVALID'
INC='INCOMPLETE'
UN='UNVERIFIED'
def num(x):
    return type(x) in (int,F) or type(x) is float and isfinite(x)
def avg(x):
    if not x: return NA
    if not all(map(num,x)): return BAD
    return F(sum(x),len(x)) if all(type(v) is int for v in x) else sum(map(F,x))/len(x)
def quant(x,p,method='Q-EMP'):
    if not num(p) or not 0<=p<=1 or method not in ('Q-EMP','Q-LIN7','Q-HF8'): return BAD
    if not x: return NA
    s=sorted(x)
    n=len(x)
    p=F(str(p))
    if method=='Q-EMP': return s[max(0,ceil(n*p)-1)]
    h=1+(n-1)*p if method=='Q-LIN7' else (n+F(1,3))*p+F(1,3)
    h=min(n,max(1,h))
    i=int(h)
    return F(s[i-1])+(h-i)*(F(s[min(i,n-1)])-F(s[i-1]))
def med(x): return quant(x,F(1,2),'Q-LIN7')
def modes(x):
    if not x: return NA
    c=Counter(x)
    high=max(c.values())
    return sorted(k for k,v in c.items() if v==high)
def weighted(x,w):
    if len(x)!=len(w) or not all(num(v) and v>=0 for v in w) or not all(map(num,x)): return BAD
    d=sum(map(F,w))
    return sum(F(a)*F(b) for a,b in zip(x,w))/d if d else BAD
def robust(x,alpha):
    if not num(alpha) or not 0<=alpha<0.5: return BAD
    if not x: return NA
    k=int(len(x)*F(str(alpha)))
    y=sorted(x)[k:len(x)-k]
    return [avg(y),avg([y[0]]*k+y+[y[-1]]*k)]
def ss(x):
    u=avg(x)
    return sum((F(v)-u)**2 for v in x)
def var(x,sample=True):
    if not all(map(num,x)): return BAD
    d=len(x)-int(sample)
    if d<=0: return NA
    return ss(x)/d
def sd(x,sample=True):
    v=var(x,sample)
    return v if isinstance(v,str) else sqrt(v)
def cv(x,ratio=True):
    if not ratio or len(x)<2 or avg(x)<=0: return NA
    q=var(x)/avg(x)**2
    r=F(isqrt(q.numerator),isqrt(q.denominator))
    return r if r*r==q else sqrt(q)
def dispersion(x,kind='conteo'):
    if kind!='conteo' or len(x)<2: return NA
    if any(type(v) is not int or v<0 for v in x): return BAD
    return var(x)/avg(x) if avg(x)>0 else NA
def mad(x):
    m=med(x)
    return med([abs(F(y)-m) for y in x])
def madn(x): return F(7413,5000)*mad(x) if x else NA
def moment(x,r):
    if not x: return NA
    u=avg(x)
    return avg([(F(v)-u)**r for v in x])
def shape(x,r,adj=False):
    n=len(x)
    if r not in (3,4): return BAD
    if n<2 or adj and n<r: return NA
    v=moment(x,2)
    if not v: return NA
    m=moment(x,r)
    if r==3:
        q=m*m/v**3
        if adj: q*=F(n*(n-1),(n-2)**2)
        root=F(isqrt(q.numerator),isqrt(q.denominator))
        return (1 if m>=0 else -1)*(root if root*root==q else sqrt(q))
    g=m/v**2-3
    return F(n-1,(n-2)*(n-3))*((n+1)*g+6) if adj else g
def freq(x):
    c=Counter(x)
    return [[k,c[k],F(c[k],len(x))] for k in sorted(c)]
def cdf(x,t): return F(sum(v<=t for v in x),len(x)) if x else NA
def line(x,t):
    if not num(t): return BAD
    ops=[operator.gt,operator.ge,operator.eq,operator.le,operator.lt]
    return [sum(op(y,t) for y in x) for op in ops]
def region(x,a,b):
    if a>b: return BAD
    return F(sum(a<=v<=b for v in x),len(x)) if x else NA
def exposure(pairs,unit='minutos'):
    if unit!='minutos': return BAD
    if not pairs or any(t is None for n,t in pairs): return INC
    if any(type(n) is not int or n<0 or not num(t) or t<0 for n,t in pairs): return BAD
    if any(t==0 for n,t in pairs): return UN
    n,t=zip(*pairs)
    d=sum(map(F,t))
    return [avg(n),d,avg(t),90*F(sum(n))/d,avg([F(90*i)/F(j) for i,j in pairs]),sum(n)]
def fences(x):
    if not x: return NA
    a,b=[quant(x,p,'Q-LIN7') for p in (F(1,4),F(3,4))]
    i=b-a
    return [a,b,i,a-F(3,2)*i,b+F(3,2)*i]
def extremes(x):
    if not x: return NA
    *_,l,h=fences(x)
    return [v for v in x if v<l or v>h]
def scores(x,v):
    if len(x)<2: return [NA,NA]
    d,s=mad(x),sd(x)
    return [(v-avg(x))/s if s else NA,F(1349,2000)*(v-med(x))/d if d else NA]
def valid_axis(x,t,axis):
    if axis not in ('aparición','calendario') or len(t)!=len(x) or any(type(v) is not int for v in t): return BAD
    if any(a>=b for a,b in zip(t,t[1:])): return BAD
    return INC if any(b-a!=1 for a,b in zip(t,t[1:])) else 'OK'
def rolling(x,t,w,fn=avg,axis='aparición'):
    status=valid_axis(x,t,axis)
    if type(w) is not int or w<1 or status==BAD: return BAD
    return [NA if i<w else INC if t[i-1]-t[i-w]!=w-1 else fn(x[i-w:i]) for i in range(1,len(x)+1)]
def temporal(x,t,k=None,axis='aparición'):
    status=valid_axis(x,t,axis)
    if status!='OK': return status
    n=len(x)
    if n<2: return NA
    z=[v-avg(x) for v in x]
    if k is None: return sum(a*b for a,b in zip(z,t))/ss(t)
    if type(k) is not int or not 1<=k<n: return BAD
    return sum(a*b for a,b in zip(z,z[k:]))/ss(x) if ss(x) else NA
def compare(x,left,right):
    if any(not 0<=a<b<=len(x) for a,b in (left,right)): return BAD
    a,b=[avg(x[i:j]) for i,j in (left,right)]
    return [a,b,b-a,(b-a)/a if a else NA,max(left[0],right[0])<min(left[1],right[1])]




from nucleo import avg,med,var,num,NA,BAD,INC,UN,F
from itertools import accumulate
def slope(x,t):
    if len(t)!=len(x) or not all(map(num,t)) or any(b<=a for a,b in zip(t,t[1:])): return BAD
    if len(x)<2:return NA
    u=avg(t)
    return sum((F(a)-u)*b for a,b in zip(t,x))/sum((F(a)-u)**2 for a in t)
def ac(x,t,k,axis='aparición',unit=None):
    if type(k)!=int or k<0 or k>=len(x):return BAD
    if len(t)!=len(x) or not all(map(num,t)) or axis not in ('aparición','calendario'):return BAD
    delta=[b-a for a,b in zip(t,t[1:])]
    if any(d<=0 for d in delta):return BAD
    if axis=='aparición' and any(d!=1 for d in delta):return INC
    if len(set(delta))>1:return NA
    if delta and delta[0]!=1 and not unit:return UN
    u=avg(x)
    z=[v-u for v in x]
    ss=sum(v*v for v in z)
    return sum(a*b for a,b in zip(z,z[k:]))/ss if ss else NA
def windows(x,t,w,axis='aparición'):
    if not num(w) or w<=0 or len(t)!=len(x) or not all(map(num,t)) or any(a>=b for a,b in zip(t,t[1:])):return BAD
    out=[[],[],[]]
    start=0
    for i,v in enumerate(t):
        if axis=='calendario':
            while t[start]<v-w:start+=1
            y=x[start:i+1]
        elif axis=='aparición' and type(w)==int:
            y=NA if i+1<w else INC if v-t[i+1-w]!=w-1 else x[i+1-w:i+1]
        else:return BAD
        if isinstance(y,str):row=[y]*3
        elif None in y:row=[INC]*3
        else:
            n=len(y)
            total=sum(y)
            row=[F(total)/n,med(y),F(n*sum(z*z for z in y)-total*total)/(n*(n-1)) if n>1 else NA]
        for col,a in zip(out,row):col.append(a)
    return out
def prefix(x):
    total=0
    n=0
    out=[]
    for i,v in enumerate(x,1):
        if v is not None:
            total+=v
            n+=1
        out.append([F(total)/n if n else NA,n,F(n,i)])
    return out
def streak(states):
    top=current=last=unknown=0
    for v in states:
        if v is None:
            unknown+=1
            current=last=0
        elif v is True:
            current+=1
            top=max(top,current)
            last=0
        elif v is False:
            current=0
            last+=1
        else:return BAD
    return [top,last,unknown]
def sequence(x,t,line,axis):
    if not num(line) or len(t)!=len(x) or any(a>=b for a,b in zip(t,t[1:])):return BAD
    signals=[]
    for i,v in enumerate(x):
        if i and axis=='aparición' and t[i]!=t[i-1]+1:signals.append(None)
        signals.append(None if v is None else v>line)
    return dict(estados=['UNKNOWN' if v is None else 'TRUE' if v else 'FALSE' for v in signals],resumen=streak(signals))


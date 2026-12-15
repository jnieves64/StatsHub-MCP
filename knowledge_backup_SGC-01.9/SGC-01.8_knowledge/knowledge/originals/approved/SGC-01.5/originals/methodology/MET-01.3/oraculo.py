from base import *
from statistics import mean, median, multimode, variance, pvariance, quantiles
from math import sqrt
a,b,c,d,e,f=read('fixtures.json')
a,b,c,d,e=[list(map(F,x)) for x in (a,b,c,d,e)]
rows=[]
def check(fd,labels,ref,got):
    assert len(labels.split())==len(ref)==len(got)
    for k,x,y in zip(labels.split(),ref,got):
        rows.append(dict(fd=fd,indicador=k,referencia=x,independiente=y,estado='PASS' if x==y else 'BLOCKED'))
u=mean(a)
v=pvariance(a)
s=variance(a)
m3=mean([(x-u)**3 for x in a])
m4=mean([(x-u)**4 for x in a])
check(1,'n suma media mediana moda var_n var_s sd_s² cv² dispersion MAD ceros g1² g2',
 [6,12,2,F(3,2),[1],F(8,3),F(16,5),F(16,5),F(4,5),F(8,5),1,F(1,6),F(6,16),F(-3,4)],
 [len(a),sum(a),u,median(a),multimode(a),v,s,s,s/u**2,s/u,median([abs(x-median(a)) for x in a]),F(a.count(0),len(a)),m3**2/v**3,m4/v**2-3])
assert m3>0
l,_,h=quantiles(b,method='inclusive')
lo,hi=l-F(3,2)*(h-l),h+F(3,2)*(h-l)
check(2,'media mediana recorte winsor q1 q3 iqr inferior superior extremos',
 [F(47,10),3,F(13,4),F(33,10),F(9,4),4,F(7,4),F(-3,8),F(53,8),[20]],
 [mean(b),median(b),mean(b[1:-1]),mean([b[1],*b[1:-1],b[-2]]),l,h,h-l,lo,hi,[x for x in b if x<lo or x>hi]])
# Posiciones de trazado de HF8 para n=5 y búsqueda inversa por tramos.
pos=[F(i,16) for i in (2,5,8,11,14)]
for j,ref in zip([0,25,50,75,90,100],[[0]*3,[1,1,F(2,3)],[2]*3,[3,3,F(14,3)],[8,6,8],[8]*3]):
    p=F(j,100)
    emp=next(x for x in c if F(c.index(x)+1,5)>=p)
    hf=c[0] if p<=pos[0] else c[-1]
    for i in range(4):
        if pos[i]<p<=pos[i+1]:
            hf=(c[i]*(pos[i+1]-p)+c[i+1]*(p-pos[i]))/(pos[i+1]-pos[i])
    check(3,f'emp{j} lin{j} hf{j}',ref,[emp,([c[0]]+quantiles(c,n=100,method='inclusive')+[c[-1]])[j],hf])
for fn,ref in [(mean,[2,3,4]),(median,[2,3,4]),(variance,[1]*3)]:
    check(4,fn.__name__,[['NA','NA',*ref]],[['NA','NA']+[fn(t) for t in zip(d,d[1:],d[2:])]])
z=[x-mean(d) for x in d]
check(4,'pendiente lag1 lag2',[1,F(2,5),F(-1,10)],[sum((d[j]-d[i])*(j-i) for i in range(5) for j in range(i))/sum(F((j-i)**2) for i in range(5) for j in range(i)),*[sum(x*y for x,y in zip(z,z[k:]))/sum(x*x for x in z) for k in (1,2)]])
p,q=mean(e[:5]),mean(e[5:])
check(5,'previa reciente diferencia relativa',[1,5,4,4],[p,q,q-p,q/p-1])
n,t=zip(*f)
rr=[F(90*x,y) for x,y in f]
check(6,'media minutos exposicion r90 simple',[3,150,50,F(27,5),F(22,3)],[mean(n),sum(t),mean(t),sum(x*y for x,y in zip(rr,t))/sum(t),mean(rr)])
save('referencias.json',rows)
print(len(rows),m3,m4,[r for r in rows if r['estado']!='PASS'])


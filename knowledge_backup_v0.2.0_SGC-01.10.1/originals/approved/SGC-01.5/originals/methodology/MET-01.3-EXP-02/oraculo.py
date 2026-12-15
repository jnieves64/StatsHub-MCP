from util import *
import statistics as st
from itertools import groupby,accumulate
from math import sqrt
f=load('fixtures.json')
out=[]
def test(k,x,y):
    out.append(dict(caso=k,esperado=x,obtenido=y,estado='PASS' if x==y else 'BLOCKED'))
x=f['a']
test('límites',[0,5,5],[min(x),max(x),max(x)-min(x)])
test('unitaria',0,max([3])-min([3]))
test('soporte',[0,2,5],sorted(set(f['support'])))
test('regiones',[F(1,2),F(1,3)],[F(sum(v<=1 for v in x),6),F(sum(v>=3 for v in x),6)])
test('líneas',[[5,0,1,6,1],[3,3,0,3,3],[2,3,1,3,4]],[[sum(v>t for v in x),sum(v<t for v in x),x.count(t),sum(v>=t for v in x),sum(v<=t for v in x)] for t in (0,1.5,2)])
groups=[(k,len(list(g))) for k,g in groupby(f['seq'])]
test('secuencia',[3,2,1],[max(n for k,n in groups if k),groups[-1][1],sum(n for k,n in groups if k is None)])
a,b=zip(*f['pairs'])
r=[F(90*v,m) for v,m in f['pairs']]
test('FD06',[150,50,45,75,950,1425,9,3,F(27,5),F(22,3),[4,6,12],6],[sum(b),st.mean(b),st.median(b),max(b)-min(b),st.pvariance(b),st.variance(b),sum(a),st.mean(a),sum(x*y for x,y in zip(r,b))/sum(b),st.mean(r),r,st.median(r)])
test('estratos',[12,6,4],[next(q for q,m in zip(r,b) if lo<=m<hi) for lo,hi in [(1,30),(30,60),(60,100)]])
test('acumulada',[1,F(3,2),2,F(5,2),3],[F(v,i) for i,v in enumerate(accumulate(f['series']),1)])
test('brecha',[1,F(1,2),2,F(2,3)],[st.mean([1]),F(1,2),st.mean([1,3]),F(2,3)])
for k in 'AB':
    t=f[k]
    test(k,[1,2 if k=='A' else 2.5,k=='A'],[st.linear_regression(t,t).slope,st.linear_regression(range(3),t).slope,t[2]-t[1]==t[1]-t[0]])
test('r0',1,F(sum((v-3)**2 for v in f['series']),4*st.variance(list(map(F,f['series'])))))
N='NOT_APPLICABLE'
U='UNVERIFIED'
for j,((n,d,e,v),ref) in enumerate(zip(f['frames'],[[F(9,10),F(7,8),F(7,10)],[F(7,10),1,F(7,10)],[0,N,0],[N,N,N],[U,1,U]]),1):
    test(f'FC-0{j}',ref,[U if y is None else F(z,y) if y else N for z,y in [(d,n),(v,e),(v,n)]])
z=[i-2 for i in x]
test('forma FD01',[F(243,512),F(-21,32)],[F(sum(i**3 for i in z),6)**2/st.pvariance(list(map(F,x)))**3,F(sum(i**4 for i in z),6)/st.pvariance(list(map(F,x)))**2-3])
b=f['b']
test('sensibilidad',[F(47,10),F(13,4),F(33,10),3],[st.mean(list(map(F,b))),F(sum(b[1:-1]),8),F(sum(max(2,min(5,v)) for v in b),10),st.mean(b[:-1])])
test('carga',[24,45600,3762000],[len(f['scenarios'])*6,sum(n*6 for n,m in f['scenarios']),sum(n*m*6 for n,m in f['scenarios'])])
save('auditoria_algebraica.json',out)
print(len(out),[r for r in out if r['estado']!='PASS'])
assert all(r['estado']=='PASS' for r in out)



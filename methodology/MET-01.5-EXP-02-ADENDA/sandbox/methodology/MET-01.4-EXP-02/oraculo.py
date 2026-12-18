from base4 import *
from fractions import Fraction as F
from statistics import mean
from itertools import product
from random import Random
seed=1401
def reference(x,w):
 z=sum(w)
 return [sum(F(i*j,z) for i,j in zip(x,w)),F(z*z,sum(i*i for i in w))]
x=[1,2,3,4,5];y=[1,3,5];a=[1,2,4];b=[1,F(1,2),F(1,4)]
f=[[['A',7,1,8,2],['A',7,2,11,5],['B',8,1,9,4],['C',9,1,None,3],['D',11,1,12,6]],[[i,i in (1,2,4,6,8)] for i in range(1,9)],dict(R=list(range(1,21)),D=list(range(1,19)),E=list(range(1,15)),V=list(range(1,13)),Q=[18],X=[15,16,17],S=list(range(5,15))),x,[x,[4,3,2,1,0],1],[[2,4,6],[14,7,0],7],[[4,90],[3,45],[2,15]],[y,a,b],[[1,2,3,4,5],[4,5,6,7]],['HIT','HIT','UNKNOWN','HIT','HIT'],[2,None,4,0,6],[[1,2,3],[1,2,3]]]
p=[F(i+j,14) for i,j in zip(a,a[::-1])]
assert reference(x,[1,2,4,8,16])==[F(129,31),F(961,341)]
assert reference([2,4,6],a)==[F(34,7),F(7,3)]
assert reference(y,p)==[3,F(98,33)] and reference(*f[-1])==[F(7,3),F(18,7)]
assert mean([F(90*i,j) for i,j in f[6]])==F(22,3)
bad='INVALID';inc='INCOMPLETE';na='NOT_APPLICABLE'
g=['NO_MATCH','UNKNOWN','MATCH']
yn=[True]*3
core=['CORE','FULL','CUSTOM']
def prof(n,v):
 return [[k,'VALID','VALID',F(3),v,[n,v,v,v],F(v,n),F(1),F(v,n)] for k in core]
pt=[
[['A1','B1'],F(3),['C','D']],
[['A2','B1'],'RETROSPECTIVE',['A2','B1','C1'],['A1','B1','C1'],'UNVERIFIED',['C']],
[2,2,2],bad,[yn,['INCOMPATIBLE']*3],[['A'],bad],
[['P2','P4','P6','P8'],F(5)],[['P6','P8'],F(7)],['A','B'],[['A'],['B'],[]],[],
[[g[min(i,j)] for i,j in product(range(3),repeat=2)],[g[max(i,j)] for i,j in product(range(3),repeat=2)],g[::-1]],
[bad,g[2],g[0],g[1]], [['1'],['2'],['3'],True],[['1'],['2']],
[20,18,14,3,1,12,2,10,8,True],[F(9,10),F(7,9),F(1,18),F(6,7),F(3,5),F(1),F(4,5),F(4,5)],
[inc,inc,F(1),na],[bad,bad,bad],[['2','3','4'],['2','4'],['1','2','4']],
reference(x,[1]*5),[[F(i,16) for i in [1,2,4,8,16]],F(129,31),F(961,341)],[[F(i,4) for i in a],F(34,7),F(7,3)],
[F(3),[F(4),F(6),F(12)],F(22,3),F(27,5),['eventos','eventos/90 min','eventos/90 min']],
[[F(1,3)]*3,F(3),F(3),p,F(3),F(98,33)], [reference(*f[-1])]*2,
[bad,bad,bad,inc,na,F(1)],[bad,bad,bad,inc],
[['4','5'],list('1234567'),list('123'),F(2,7),na],[list('123'),[F(1,4),F(1,2),F(1,4)]],
[True,True,True,bad],[True,[F(1),F(2)],'LIMITADA','ABSTENCION','marco insuficiente',bad],
[[2,5],[2,2]],[[F(i) for i in (2,2,3,2,3)],[F(1),F(1,2),F(2,3),F(3,4),F(4,5)],4],
[inc,F(3),inc],[bad,bad,[1,3],na],[2,1,1],[True]*5,[True]*4,[prof(5,4),prof(5,5)]]
ex=[[['1','2'],['2'],['1'],['2'],['1'],['2'],['1'],['1','2'],'ajustada'],[['3','4','5'],['4','5']],[['1'],['1']],[True,inc],['HA10',na],[True,True],[na,None,None,na],[64,4288,True,True,True],[8,True,True],True]
assert len(pt)==40 and len(ex)==10
def encode(x):
 if type(x)==F:return str(x)
 if isinstance(x,list):return list(map(encode,x))
 return x
rng=Random(seed)
save(X/'fixtures.json',dict(seed=seed,FM=f,datos_base=[rng.randrange(1,10) for _ in range(200)],escenarios=[[100,50,4],[500,100,6],[2000,100,8],[5000,200,10]],ventanas=list(range(3,13))))
save(X/'oraculos.json',dict(PT=encode(pt),EX=encode(ex),MUT=[6,1,3,4,11,12,7,20,18,20,22,22,30,33,38]))
save(X/'congelado.json',{n:sha((X/n).read_bytes()) for n in ('fixtures.json','oraculos.json','oraculo.py')})
from preparar import *
from fractions import Fraction as F
B,I,N='INVALID','INCOMPLETE','NOT_APPLICABLE'
f=load(T/'esperados.json')['FE']
assert F(7*90,135)==F(14,3) and F(16*90,225)==F(32,5)
pc=[[9,'27/5','32/5',1],True,[10,6,3,B,True],[True,True,[True,True,False],[True,True,False],[True,True,False],I],
 [2,['U'],'1/2',['S']], [['2','3'],['0','1']], [[],I,0], [f[5],f[6],f[4]],
 B,[1,B],[3,B,B],[[B]*4,f[9],True],
 [B,B,B,'2/5'],['4/5',B,180],[B]*9+[I,B,B],['1/2',N,I,N,B,I],
 [[0,0,30,90],True,True],[f[12],f[12],'3/25'],[True,True,B,B,B,B,B,B,90],[f[13],801,[45,45,0,2025]]]
plan=[l for l in P.read_text('utf8').splitlines() if l.startswith('- PC-EP')]
assert len(pc)==len(plan)==20
save('pc.json',[dict(id=f'PC-EP{i:02}',entrada=s,expected=v) for i,(s,v) in enumerate(zip(plan,pc),1)])
save('congelado.json',{k:sha(T/k) for k in ['pc.json','congelar.py','casos.py','fixtures.json','esperados.json','oraculo.py']})

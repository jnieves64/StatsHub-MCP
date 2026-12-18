from base4 import *
from fractions import Fraction as Q
from statistics import mean
f=dict(day=[1,2,3,4,5],pos=[0,1,2,3,4],values=[1,2,3,4,5],eligible=[True,False,False,False,True],
 cutoff='2026-01-06T00:00Z',known='2026-01-05T00:00Z',future='2026-01-07T00:00Z',
 h=1,signed=[-2,1],bad=['NaN','Infinity','-Infinity'],weights=[1,1],synthetic=dict(id='SYN-SIGNED',domain='finite real'),
 domains={'conteo':[1,3,-1],'proporción':[0.25,0.75,1.2],'duración':[15,45,-1],'modelo':[0.5,1.5,-1],'binaria':[0,1,2],
 'categoría':['A','B',''],'instante':[dict(periodo='H1',reloj='local',minuto=1),dict(periodo='H1',reloj='local',minuto=3),dict(periodo='OT',reloj='local',minuto=4)]},
 extras={'estados':['HIT','EXCLUDED','UNKNOWN','INVALID','HIT'],'hueco':[0,1,3,4],'revisiones':['1','2'],'factor_negativo':-1,'cero':0,'ampliacion':'justificación sintética','eje_invalido':'FAKE','comparacion':[100,30,5,3]})
# Cálculo independiente. La razón de pesos se expresa mediante potencias enteras.
def exact(d):
 w=[Q(1,2**i) for i in d]
 return [d,w,Q(w[0]+5*w[1],sum(w))]
bad='INVALID';inc='INCOMPLETE';valid='VALID'
expected=[
 [[0,1,2,3,4],['HIT','EXCLUDED','EXCLUDED','EXCLUDED','HIT'],[1,1],2],
 [[0,1],['HIT','HIT'],[2,2]],
 [inc,inc,Q(3),inc],
 [inc,1,inc,2],
 exact([4,0]),exact([1,0]),exact([5,1]),
 [3,3,True],
 inc,bad,bad,
 [[inc]*4,[bad]*4,[bad]*4,[bad]*4,[valid]*4,True,True,True],
 [mean(map(Q,f['signed'])),Q(2)],
 [['1'],['2'],Q(1)],bad,[bad]*6]
catalog=load(A/'catalogo_variables.json')
assert catalog==load(C/'variables.json') and len(catalog)==64
for i in range(4):
 group={}
 for r in catalog:
  k=r['naturaleza'];v=f['domains'][k]
  numeric=k not in ['categoría','instante']
  x=mean(Q(str(t)) for t in v[:2]) if numeric else None
  for unit in r['observacion']:
   group[r['id']+'|'+unit]=[
    [['1','2','3','4'],['1','2'],['3','4'],['OBSERVED' if v[0]!=0 else 'ZERO','OBSERVED','OBSERVED','ABSENT']],
    [valid,Q(2),x] if numeric else ['NOT_APPLICABLE',None,None],
    [valid,[2,4]] if numeric else ['NOT_APPLICABLE',None],
    [valid,2,valid if numeric else 'UNVERIFIED' if k=='instante' else 'NOT_APPLICABLE',x]
   ][i]
 expected.append(group)
assert len(expected)==20 and expected[12]==[Q(-1,2),2]
save(X/'fixtures_PC.json',f)
save(X/'oraculos_PC.json',dict(PC=expected,MC=[1,5,9,13,14],extra=dict(invalid_anchor=[[4],[1]],gap=[1,2],mixed=[1,2],nonfinite=bad,wrong_version=bad)))
save(X/'sello.json',{n:sha((X/n).read_bytes()) for n in ['congelar.py','fixtures_PC.json','oraculos_PC.json','oraculos.json','fixtures.json','ensayo.py','mutar.py','motor4.py','api4.py']})
print(len(expected),len(group))
from adaptar import *
from pre import save
matrix=[];checks=[]
for k,r in cat.items():
 kind=r['naturaleza']
 x={'conteo':2,'modelo':.25,'duración':20,'proporción':.5,'categoría':'D','instante':dict(periodo='H1',reloj='local',minuto=5),'binaria':1}[kind]
 for d in range(1,6):
  c=cell(k,d);matrix.append(c)
  for unit in r['observacion']:
   ref=dict(entity='A',period='REG',mode='REAL',unit=unit,scope='segmento',version=r['version'],cut='2026-01-02T00:00Z')
   for proof in ([True,False] if c['clase']=='CONDITIONAL' else [True]):
    ctx=ref|dict(proof=proof,dimension=['min','opportunity','action','context',None][d-1],available='2026-01-01T00:00Z',denominator=c['candidato'],evidence='fixture',aggregate=True)
    y=apply(k,d,x,40,ref,ctx)
    goal=x if d==5 else NA if c['clase']==NA else I if not proof else F(x)*F(9,4) if d==1 else F(x)/40
    checks.append(dict(id=k,de=c['de'],unit=unit,proof=proof,x=x,y=40,expected=goal,actual=y,passed=goal==y))
save('matriz.json',matrix);save('funcional.json',checks)
print(len(matrix),Counter(v['clase'] for v in matrix),len(checks),sum(not i['passed'] for i in checks))
assert len(matrix)==320 and all(i['passed'] for i in checks)

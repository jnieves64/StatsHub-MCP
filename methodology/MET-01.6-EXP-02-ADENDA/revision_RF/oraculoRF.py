from local import *
from fractions import Fraction as F
import math
def planrf():
 tests={}
 def add(k,template,goal,**changes):
  tests[k]=dict(template=template,changes=changes,expected=dict(state=goal if isinstance(goal,str) else 'ZERO' if goal==0 else 'OBSERVED',value=None if isinstance(goal,str) else goal,decision='ABSTAIN' if isinstance(goal,str) else 'EMIT'))
 b='INVALID';i='INCOMPLETE'
 add('RF-01','joint',b,values=[2,2])
 add('RF-01.component','joint',b,values=[0,2])
 add('RF-01.low','joint',b,values=[-1,1])
 add('RF-02','joint',i,values=[0,1],base=None)
 add('RF-02.incompatible','joint',b,values=[0,1],base='otra')
 add('RF-02.eligibility','joint',i,values=[0,1],eligible=None)
 for x in [0,1]:add('control.'+str(x),'joint',x,values=[x,x])
 add('control.mix','joint',F(1,4),values=[0,1])
 different=dict(var='OFF-08',season='S2',contract='2.0')
 add('RF-03','FC15',b,**different)
 for key,v in (different|dict(variable='OFF-08',variable_id='OFF-08',contract_version='2.0')).items():add('RF-03.'+key,'FC15',b,**{key:v})
 add('control.fit','FC15',2,var='OFF-01',season='S',contract='1.0')
 for j,x in enumerate([1,0,False,[],[True],'1',[[1]],[1,0]]):add('RF-04'+('' if not j else '.'+str(j)),'FC15',b,target=x)
 for field in ['proof','transfer']:
  for j,x in enumerate(['fecha invalida',False,0,{},'2026-01-01','2026-02-30T00:00:00Z']):
   add('RF-05' if not j and field=='proof' else 'RF-05.'+field+str(j),'AC-03ok',b,**{field:x})
  add('control.missing.'+field,'AC-03ok',i,**{field:None})
  add('control.future.'+field,'AC-03ok',i,**{field:'2026-01-11T00:00:00Z'})
 add('control.transfer','AC-03ok',10,proof='2026-01-10T12:00:00Z')
 return tests
def check(k,t,out,ref):
 fit=t['template']=='FC15';v=out['results'][3] if fit else out['auxiliary']
 e=t['expected']
 assert v['state']==e['state'] and v['decision'][0]==e['decision'] and v['decision'][1],(k,v)
 if e['value']==None:
  assert v['value']==None and (fit or out['aux']==v['state'])
 elif fit:assert math.isclose(v['value'],float(e['value']),abs_tol=1e-9,rel_tol=1e-8)
 else:assert F(v['value'])==F(e['value'])
 for j,(x,y) in enumerate(zip(out['results'],ref['results'])):
  if (fit and j==3) or t['template']=='joint' and set(t['changes'])&{'base','eligible'}:continue
  for f in ['state','value','decision','dependencies']:assert x[f]==y[f],(k,j,f)
 assert len(out['results'])==6
 return v
if __name__=='__main__':
 tests=planrf();write('fixtures.json',tests)
 write('sello.json',dict(fecha=stamp(),instrumentos={p.name:sha(p.read_bytes()) for p in E.iterdir() if p.is_file()},referencias=readrf('copia.json'),plantillas=sha((W/'plan.json').read_bytes()),faseB=sha((H/'A.json').read_bytes())))
 print(len(tests))

from pathlib import Path
from copy import deepcopy
import json,sys,types
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
import probabilistico as p
from comparar_RF import rfcheck
from comparar import check
def read(n):return json.loads((W/n).read_bytes())
def run():
 cases=read('casos_RF.json');old=read('casos_utf8.json');successors=read('sucesores.json')
 source=(W/'demo/probabilistico.py').read_text('utf8')
 mutants=[
  ('RF-R01','RF-MP01.1',cases['RF-MP01.1'],"mass=log_mass.exp()","mass=(r*(r/(r+mu)).ln()).exp()"),
  ('RF-R02','RF-MP02.2',cases['RF-MP02.2'],"check_available(basis,o);check_context(basis,o)","check_context(basis,o)"),
  ('RF-R03','RF-MP03.1',cases['RF-MP03.1'],"if d['parameters'].get('abstentions'):decision='ABSTAIN'","if False:decision='ABSTAIN'"),
  ('H-M2','FP-09.future',deepcopy(old['FP-09.future']),"status=mi.when(q['available'],o['cut']);need(not status,status)","status=None"),
  ('H-M3','FP-07.mass',deepcopy(successors['FP-07.mass']),"need(sum(weights)==1)","weights=[w/sum(weights) for w in weights]"),
  ('H-M4','FP-01.base',old['FP-01.base'],"result.update(table=rows,omitted=float(1-v),operations=budget-remaining[0])","result.update(table=rows,omitted=0,operations=budget-remaining[0],value=1.0)")]
 results={}
 for mid,key,c,old_text,new_text in mutants:
  if mid=='H-M2':c['input']['source']['value']=2
  if mid=='H-M3':c['input']['source']['value']='21/10'
  assert source.count(old_text)==1,mid
  base=p.evaluate(**c['input'])
  assert not rfcheck(key,c,base),(mid,rfcheck(key,c,base))
  modified=types.ModuleType('isolated_mutant');modified.__file__=p.__file__
  exec(compile(source.replace(old_text,new_text),'mutation','exec'),modified.__dict__)
  bad=modified.evaluate(**c['input'])
  errors=rfcheck(key,c,bad)
  if mid=='RF-R01':detected=bool(errors) and bad['queries'][0]['value']==1.0
  elif mid=='RF-R03':detected=bool(errors) and bad['decision']=='EMIT' and bad['value']==base['value']
  elif mid=='H-M4':detected=bool(errors) and bad['queries'][7]['value']==1.0
  else:detected=bool(errors) and bad['state'] in ('OBSERVED','ZERO')
  results[mid]=dict(detected=detected,case=key,input=c['input'],expected=c['expected'],base=base,mutated=bad,errors=errors,changes=[old_text,new_text])
 return results
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

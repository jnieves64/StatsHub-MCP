from pathlib import Path
import sys,json,types
from copy import deepcopy
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
import probabilistico as p
from comparar import check
def run():
 cases=json.loads((W/'casos_utf8.json').read_bytes())
 source=(W/'demo/probabilistico.py').read_text('utf8')
 mutations=[
 ('M1','FP-08.OFF-11',"need(not o['var'].startswith('EXP-') and nature in ('conteo','proporci\u00f3n'),NA)","need(True)"),
 ('M2','FP-09.future',"status=mi.when(q['available'],o['cut']);need(not status,status)","status=None"),
 ('M3','FP-07.mass',"need(sum(weights)==1)","weights=[w/sum(weights) for w in weights]"),
 ('M4','FP-01.base',"result.update(table=rows,omitted=float(1-v),operations=budget-remaining[0])","result.update(table=rows,omitted=0,operations=budget-remaining[0],value=1.0)")]
 out={}
 for mid,k,old,new in mutations:
  assert source.count(old)==1,(mid,old)
  case=deepcopy(cases[k])
  if mid=='M1':case['input']['source']['scale']='eventos esperados'
  if mid=='M2':case['input']['source']['value']=2
  if mid=='M3':case['input']['source']['value']='21/10'
  base=p.evaluate(**case['input'])
  module=types.ModuleType('mutation');module.__file__=p.__file__
  exec(compile(source.replace(old,new),'mutation','exec'),module.__dict__)
  bad=module.evaluate(**case['input'])
  errors=check(case,bad)
  if mid=='M4':detected=bool(errors) and bad['queries'][7]['value']==1.0
  else:detected=base['state']==case['expected']['state'] and bad['state'] in ('ZERO','OBSERVED')
  out[mid]=dict(detected=detected,case=k,base=base,mutated=bad,changes=[old,new],errors=errors)
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

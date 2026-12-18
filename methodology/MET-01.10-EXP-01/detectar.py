from pathlib import Path
import sys,json,types
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
import dependencia as md
from comparar import check
def run():
 cases=json.loads((W/'casos.json').read_bytes())|json.loads((W/'sucesores_y_fronteras.json').read_bytes())|json.loads((W/'casos_adicionales.json').read_bytes())
 src=(W/'demo/dependencia.py').read_text('utf8')
 changes=[
 ('M1','FD-06.no_independence',"hypothesis=candidate.get('independence')","hypothesis=candidate.get('independence') or dict(source='synthetic',revision=1,available=x['cut'],authorized=True,independent=True,estimands=relation['estimands'])"),
 ('M2','FD-04.third',"need(r.get(k) is not None,I);need(r[k]==o[k])","need(r.get(k) is not None,I);need(k=='team' or r[k]==o[k])"),
 ('M3','boundary.FD04.subset_pair',"if kind=='SUBSET':need(y<=x)","if kind=='SUBSET':need(True)"),
 ('M4','FD-06.abstain',"and all(v=='EMIT' for v in active)","and True")]
 out={}
 for mid,k,old,new in changes:
  assert src.count(old)==1,(mid,old)
  c=cases[k];base=md.evaluate_dependency(**c['input']);assert not check(c,base)
  mod=types.ModuleType('mutant');mod.__file__=md.__file__;exec(compile(src.replace(old,new),'mutant','exec'),mod.__dict__)
  bad=mod.evaluate_dependency(**c['input']);err=check(c,bad)
  if mid=='M4':semantic=bad['decision']=='EMIT' and bad['queries'][0]['decision']=='EMIT'
  elif mid=='M3':semantic=bad['state']=='OBSERVED' and any(int(x.split(',')[1])>int(x.split(',')[0]) for x in bad['mass'])
  else:semantic=bad['state']=='OBSERVED'
  out[mid]=dict(case=k,input=c['input'],expected=c['expected'],base=base,mutated=bad,errors=err,detected=bool(err) and semantic,changes=[old,new])
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

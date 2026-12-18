from pathlib import Path
import json,sys,types
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
import dependencia as md
from comparar_RF import check_RF
def run():
 cases=json.loads((W/'casos_RF.json').read_bytes());src=(W/'demo/dependencia.py').read_text('utf8')
 changes=[
 ('M-RF1','RF-MD01.1',"if model=='MD-01' and 'fixed_sum' in relation:fixed_sum_feasible(a,b,relation,budget)","if False:fixed_sum_feasible(a,b,relation,budget)"),
 ('M-RF2','RF-MD02.1',"dec=pair_proof(rel,pair);need(rel.get('authorized')","dec=proof(rel,x);need(rel.get('authorized')"),
 ('M-RF3','RF-MD03.1',"need(record['estimand']==relation['estimands'][0 if side=='x' else 1])","need(True)")]
 out={}
 for mid,k,old,new in changes:
  assert src.count(old)==1,(mid,old)
  c=cases[k];base=md.evaluate_dependency(**c['input']);assert not check_RF(c,base)
  mod=types.ModuleType('mutant');mod.__file__=md.__file__;exec(compile(src.replace(old,new),'mutant','exec'),mod.__dict__)
  bad=mod.evaluate_dependency(**c['input']);errs=check_RF(c,bad)
  semantic=bad['state']=='OBSERVED' and bad['decision']=='EMIT' and bad['queries'][0]['decision']=='EMIT'
  out[mid]=dict(case=k,input=c['input'],expected=c['expected'],base=base,mutated=bad,errors=errs,detected=bool(errs) and semantic,changes=[old,new])
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

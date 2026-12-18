from pathlib import Path
import json,sys,types
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
import contexto_tactico as ct
from comparar import check
def run():
 cases=json.loads((W/'casos_RF.json').read_bytes())
 src=(W/'demo/contexto_tactico.py').read_text('utf8')
 mutations=[
 ('M-RF1','RF-CT01.1'," scope_fields(q,expected)\n if not active:return None"," pass\n if not active:return None"),
 ('M-RF2','RF-CT02.1',"probability_dec=decision(o,policy,[candidate_dec])","probability_dec=decision(o,policy,['EMIT'])")]
 out={}
 for mid,k,old,new in mutations:
  assert src.count(old)==1,mid
  c=cases[k];base=ct.dispatch(**c['input']);assert not check(c,base)
  module=types.ModuleType('isolated');module.__file__=ct.__file__
  exec(compile(src.replace(old,new),'mutation','exec'),module.__dict__)
  bad=module.dispatch(**c['input']);errs=check(c,bad)
  if mid=='M-RF1':semantic=bad['profiles'][0]['descriptors']['T01']['state']=='OBSERVED' and bad['adjusted']['value']=='18' and bad['adjusted']['decision']=='EMIT'
  else:semantic=bad['adjusted']['value']=='18' and bad['probability']['context']['decision']=='EMIT' and bad['probability']['context']['queries'][0]['decision']=='EMIT'
  out[mid]=dict(detected=bool(errs) and semantic,case=k,input=c['input'],expected=c['expected'],base=base,mutated=bad,errors=errs,changes=[old,new])
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

from pathlib import Path
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from contexto_tactico import dispatch,Facade
from comparar import check
def run():
 cases=json.loads((W/'casos.json').read_bytes())|json.loads((W/'casos_impacto.json').read_bytes())|json.loads((W/'casos_limites.json').read_bytes())
 out={};cache=Facade()
 for k,c in cases.items():
  v=dispatch(**c['input']);cached=cache.evaluate(**c['input']);assert v==cached
  cached.clear();assert cache.evaluate(**c['input'])==v
  out[k]=dict(result=v,errors=check(c,v))
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

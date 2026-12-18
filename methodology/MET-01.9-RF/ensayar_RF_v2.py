from pathlib import Path
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from contexto_tactico import dispatch,Facade
from comparar import check
def run():
 cases=json.loads((W/'casos_RF.json').read_bytes())|json.loads((W/'casos_frontera.json').read_bytes());f=Facade();out={}
 for key,c in cases.items():
  v=dispatch(**c['input']);cached=f.evaluate(**c['input']);assert v==cached
  cached.clear();assert f.evaluate(**c['input'])==v
  out[key]=dict(result=v,errors=check(c,v))
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

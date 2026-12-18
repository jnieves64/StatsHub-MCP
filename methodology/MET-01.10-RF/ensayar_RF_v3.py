from pathlib import Path
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from dependencia import evaluate_dependency,Facade
from comparar_RF import check_RF
def run():
 cases=json.loads((W/'casos_RF.json').read_bytes())|json.loads((W/'casos_frontera.json').read_bytes())|json.loads((W/'caso_soporte.json').read_bytes());f=Facade();out={}
 for k,c in cases.items():
  v=evaluate_dependency(**c['input']);cached=f.evaluate(**c['input']);assert v==cached
  cached.clear();assert f.evaluate(**c['input'])==v
  out[k]=dict(result=v,errors=check_RF(c,v))
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

from pathlib import Path
import sys,json
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from dependencia import evaluate_dependency,Facade
from comparar import check
def run():
 cases=json.loads((W/'casos.json').read_bytes())|json.loads((W/'sucesores_y_fronteras.json').read_bytes())|json.loads((W/'casos_adicionales.json').read_bytes());f=Facade();out={}
 for k,c in cases.items():
  r=evaluate_dependency(**c['input']);v=f.evaluate(**c['input']);assert v==r
  v.clear();assert f.evaluate(**c['input'])==r
  out[k]=dict(result=r,errors=check(c,r))
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

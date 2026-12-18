from pathlib import Path
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from probabilistico import Facade,evaluate,uid
from comparar import check
def run():
 cases=json.loads((W/'casos_utf8.json').read_bytes())|json.loads((W/'casos_adicionales.json').read_bytes())|json.loads((W/'casos_tabla.json').read_bytes())
 f=Facade();results={}
 for k,c in cases.items():
  out=evaluate(**c['input']);cached=f.evaluate(**c['input'])
  assert out==cached
  cached.clear();assert f.evaluate(**c['input'])==out
  try:errors=check(c,out)
  except (IndexError,KeyError) as e:errors=[['missing query or field',str(e)]]
  results[k]=dict(errors=errors,result=out)
 return results
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

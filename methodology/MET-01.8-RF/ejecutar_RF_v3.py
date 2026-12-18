from pathlib import Path
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from probabilistico import evaluate,Facade
from comparar_RF import rfcheck
def read(n):return json.loads((W/n).read_bytes())
def run():
 groups={'rf':read('casos_RF.json'),'successors':read('sucesores.json'),'boundary':read('casos_frontera.json')|read('casos_MI.json'),'literal':read('casos_utf8.json')|read('casos_adicionales.json')|read('casos_tabla.json')}
 results={};api=Facade()
 for group,cases in groups.items():
  results[group]={}
  for k,c in cases.items():
   out=evaluate(**c['input']);cached=api.evaluate(**c['input']);assert out==cached
   cached.clear();assert api.evaluate(**c['input'])==out
   try:errors=rfcheck(k,c,out)
   except (KeyError,IndexError,TypeError,ValueError) as e:errors=[['comparator: missing/invalid output',str(e)]]
   results[group][k]=dict(errors=errors,result=out)
 return results
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

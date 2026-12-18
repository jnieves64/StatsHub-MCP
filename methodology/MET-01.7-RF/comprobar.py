import json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'demo'))
from individual import Facade
def run():
 engine=Facade()
 results={}
 for key,case in json.loads((root/'casos.json').read_bytes()).items():
  result=engine.estimate(**case['input'])['results'][case['field']]
  value=result['value'] if result['value'] is not None else result['state']
  ok=value==case['value'] and result['decision']==case['decision'] and (case['n'] is None or result['n']==case['n'])
  results[key]=dict(ok=ok,result=result)
 return results
if __name__=='__main__':
 print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

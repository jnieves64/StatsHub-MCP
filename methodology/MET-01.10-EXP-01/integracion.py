from pathlib import Path
import sys,json
from copy import deepcopy
from fractions import Fraction as F
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from dependencia import Facade,evaluate_dependency
def run():
 inputs=json.loads((W/'demo/entrada_MD_final.json').read_bytes());f=Facade();out=[f.evaluate(**q) for q in inputs]
 a,b,c,d,e,z=out
 checks={}
 checks['CT_CM']=a['marginals']['x']['lineage']['base']['value']=='15' and a['marginals']['x']['mean']=='18' and a['moments']['mean_y']=='6'
 checks['hierarchy']=a['queries'][0]['state']=='OBSERVED' and a['queries'][1]['value']=='0'
 checks['empirical']=b['queries'][0]['value']=='1/2'
 checks['bounds']=c['queries'][0]['bounds']==['1/4','1/2'] and c['queries'][0]['value'] is None
 checks['product']=d['queries'][0]['value']=='3/8'
 checks['MI']=e['marginals']['x']['mean']=='5/2' and e['queries'][0]['value'] is None
 checks['no_independence']=z['state']=='INCOMPLETE' and z['bounds_fallback'][0]['value'] is None
 q=deepcopy(inputs[0]);q['candidate']['binomial']['p']='1/2';checks['cache.p']=f.evaluate(**q)['config_id']!=a['config_id']
 q=deepcopy(inputs[2]);q['policy']=None;checks['cache.policy']=f.evaluate(**q)['config_id']!=c['config_id']
 q=deepcopy(inputs[2]);q['relation']['revision']=2;checks['cache.relation']=f.evaluate(**q)['config_id']!=c['config_id']
 q=deepcopy(inputs[2])
 for side in ('x','y'):
  for o in (q['pair'][side],q['relation'][side],q['sources'][side]['input']['objective']):o['cut']='2026-01-10T11:00:00Z'
 checks['cache.cut']=f.evaluate(**q)['config_id']!=c['config_id']
 q=deepcopy(inputs[2])
 for k in ('pair','sources','relation'):q[k]['x'],q[k]['y']=q[k]['y'],q[k]['x']
 for t in q['queries']:t['x'],t['y']=t['y'],t['x']
 checks['orientation']=f.evaluate(**q)['queries'][0]['bounds']==c['queries'][0]['bounds']
 t=f.evaluate(**inputs[0]);t['marginals'].clear();checks['cache.isolation']=f.evaluate(**inputs[0])==a
 checks['direct']=all(evaluate_dependency(**q)==v for q,v in zip(inputs,out))
 return dict(checks=checks,outputs=out)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

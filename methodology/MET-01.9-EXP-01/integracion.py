from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from contexto_tactico import Facade,dispatch
def run():
 inputs=json.loads((W/'demo/entrada_CT.json').read_bytes());f=Facade();out=[f.evaluate(**q) for q in inputs]
 a,b,c=out;checks={}
 checks['CM02']=a['base']['value']=='15' and a['adjusted']['value']=='18' and a['base']['origin']['producer']['results'][1]['value']==15
 checks['MI_projection']=b['base']['value']=='5/2' and b['adjusted']['value']=='3' and b['base']['origin']['producer']['results']['projection']['value']=='5/2'
 checks['MP02']=a['probability']['context']['model']=='MP-02' and a['probability']['context']['variance']=='180'
 checks['MP01']=b['probability']['context']['model']=='MP-01' and b['probability']['context']['mean']=='3'
 checks['profiles']=a['profiles'][0]['descriptors']['T01']['value']=='11/20' and a['profiles'][1]['descriptors']['T01']['value']=='9/20' and a['matchup']['descriptors']['T01']['value']=='1/10'
 checks['abstention']=c['adjusted']['value']=='18' and c['probability']['context']['state']=='INCOMPLETE' and c['probability']['base']['mean']=='15'
 checks['CT_link']=all(r['probability']['context']['CT_link']['materialization_id']==r['adjusted']['materialization_id'] for r in (a,b))
 checks['sensitivity']=all(len(r['comparison']['differences'])==3 for r in (a,b))
 for field,update in [('beta',3),('id','changed'),('available','2026-01-02T00:00:00Z')]:
  q=deepcopy(inputs[0]);q['candidate']['effect'][field]=update
  if field=='id':q['candidate']['probability']['context']['effect_id']=update
  checks['cache.'+field]=f.evaluate(**q)['config_id']!=a['config_id']
 q=deepcopy(inputs[0]);q['objective']['cut']='2026-01-10T11:00:00Z';q['base']['input']['o']['cut']=q['objective']['cut'];checks['cache.cut']=f.evaluate(**q)['config_id']!=a['config_id']
 q=deepcopy(inputs[1]);q['context']['scenario']['role']='other';checks['cache.role']=f.evaluate(**q)['config_id']!=b['config_id']
 x=f.evaluate(**inputs[0]);x['probability'].clear();checks['cache.isolation']=f.evaluate(**inputs[0])==a
 checks['direct']=all(dispatch(**q)==r for q,r in zip(inputs,out))
 return dict(checks=checks,outputs=out)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

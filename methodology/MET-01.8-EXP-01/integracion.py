from pathlib import Path
from fractions import Fraction as F
from copy import deepcopy
import json,sys
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
from probabilistico import Facade,evaluate,uid,rf
def run():
 inputs=json.loads((W/'demo/entrada_probabilistica.json').read_bytes());api=Facade()
 out=[api.evaluate(**x) for x in inputs]
 expected=[('15','15'),('15','60'),('15','15/2'),('15','1'),('189/100','37449/10000'),('189/100','189/100')]
 checks={}
 for i,(mean,var) in enumerate(expected):
  r=out[i];checks['demo.'+str(i)]=F(r['mean'])==F(mean) and F(r['variance'])==F(var) and r['decision']=='EMIT' and all(q['state'] in ('ZERO','OBSERVED') for q in r['queries'])
 checks['demo.abstention']=out[6]['state']=='INCOMPLETE' and out[6]['decision']=='ABSTAIN'
 checks['demo.CM02']=out[0]['origin']['producer']['results'][1]['value']==15
 checks['demo.MI05']=out[4]['origin']['producer']['results']['scenario']['value']=='189/100'
 checks['demo.distinct']=out[4]['queries'][0]['value']!=out[5]['queries'][0]['value']
 x=deepcopy(inputs[1]);x['candidate']['r']=6
 checks['cache.parameter']=api.evaluate(**x)['config_id']!=out[1]['config_id']
 x=deepcopy(inputs[0]);x['objective']['cut']='2026-01-10T11:00:00Z';x['source']['input']['o']['cut']=x['objective']['cut']
 checks['cache.cut']=api.evaluate(**x)['config_id']!=out[0]['config_id']
 r=api.evaluate(**inputs[0]);r['queries'].clear();checks['cache.isolation']=api.evaluate(**inputs[0])==out[0]
 # Preserve independent upstream source abstention.
 x=deepcopy(inputs[0]);x['source']['input']['minimum']=99
 checks['source.abstain']=api.evaluate(**x)['decision']=='ABSTAIN'
 # An altered profile with equal mean must not be accepted as the actual MI distribution.
 x=deepcopy(inputs[4]);x['candidate']['parts'][0]['mean']='5/2';x['candidate']['parts'][1]['mean']='13/10'
 checks['scenario.identity']=api.evaluate(**x)['state']=='INVALID'
 return dict(checks=checks,outputs=out)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

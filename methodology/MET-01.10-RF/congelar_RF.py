from pathlib import Path
from copy import deepcopy
import json
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def write(n,x):(W/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=True,indent=2),'utf8')
original=read('casos.json')|read('casos_adicionales.json')|read('sucesores_y_fronteras.json')
def load(k):return deepcopy(original[k]['input'])
cases={}
def expected(q,state):
 e={'state':state,'decision':'ABSTAIN','value':None}
 for i in range(len(q['queries'])):e.update({f'queries/{i}/state':state,f'queries/{i}/value':None,f'queries/{i}/decision':'ABSTAIN'})
 return e
def add(k,q,e):cases[k]=dict(input=deepcopy(q),expected=e)
def bad(k,q,state='INVALID'):add(k,q,expected(q,state))
q=load('FD-01.one');q['relation']['fixed_sum']=0;bad('RF-MD01.1',q)
q=load('FD-06.product');q['relation']['game']='OTHER';bad('RF-MD02.1',q)
q=load('FD-03.empirical');q['candidate']['sample'].update(game='OTHER',league='OTHER');bad('RF-MD02.2',q)
q=load('FD-06.product');q['policy'].update(game='OTHER',available=q['pair']['x']['available'],source='synthetic',revision=1);bad('RF-MD02.3',q)
q=load('boundary.FD10.equal_external');q['relation']['estimands']=['conditional','conditional'];bad('RF-MD03.1',q)
q=load('FD-08.binomial');s=deepcopy(q['sources']['x']);s['input']['objective']=deepcopy(q['pair']['y']);s['input']['source'].update(value=1,estimand='conditional');s['input']['candidate'].update(p='1/4');q['sources']['y']=s;q['candidate']['require_equal']=True;bad('RF-MD03.2',q)
q=deepcopy(cases['RF-MD01.1']['input']);q['relation']['fixed_sum']=2;add('control.fixed_sum_two',q,original['FD-01.one']['expected'])
q=deepcopy(q);y=deepcopy(load('FD-10.same_mean')['sources']['y']);y['input']['objective']=deepcopy(q['pair']['y']);q['sources']['y']=y;bad('boundary.reflected_mass',q)
q=load('FD-01.one');q['relation']['fixed_sum']=4
for side in ('x','y'):
 d=q['sources'][side]['input'];d['source']['value']=2
 d['candidate']=dict(source='synthetic',revision=1,available='2026-01-01T00:00:00Z',model='MP-01',hypothesis=True)
bad('boundary.unbounded_support',q)
q=load('FD-01.bounds');q['relation']['fixed_sum']=1;q['sources']['y']['input']['source']['value']='1/4';q['sources']['y']['input']['candidate']['p']='1/4'
add('control.reflected_compatible',q,{'state':'OBSERVED','compatibility':True,'queries/0/bounds':['0','1/4'],'queries/0/value':None})
# A reflected finite law that violates the additional subset constraint.
q=load('FD-02.subset');q['relation']['fixed_sum']=1
for side in ('x','y'):q['sources'][side]['input']['source']['value']='1/2';q['sources'][side]['input']['candidate']['p']='1/2'
bad('boundary.fixed_sum_subset',q)
q=deepcopy(cases['RF-MD02.1']['input']);q['relation']['game']=q['pair']['x']['game'];q['relation'].update(league=q['pair']['x']['league'],cut=q['pair']['x']['cut'],unit='TEAM_MATCH');add('control.relation',q,original['FD-06.product']['expected'])
q=deepcopy(cases['RF-MD02.2']['input']);q['candidate']['sample'].update(game=q['pair']['x']['game'],league=q['pair']['x']['league'],unit='TEAM_MATCH',x=deepcopy(q['pair']['x']),y=deepcopy(q['pair']['y']));add('control.sample',q,original['FD-03.empirical']['expected'])
q=deepcopy(cases['RF-MD02.3']['input']);q['policy']['game']=q['pair']['x']['game'];q['policy'].update(unit='TEAM_MATCH',league=q['pair']['x']['league'],x=deepcopy(q['pair']['x']),y=deepcopy(q['pair']['y']));add('control.policy',q,original['FD-06.product']['expected'])
for where in ('sample','policy'):
 for t,st in [('2030-01-01T00:00:00Z','INCOMPLETE'),('bad-date','INVALID')]:
  q=deepcopy(cases['control.'+where]['input'])
  target=q['candidate']['sample'] if where=='sample' else q['policy'];target['available']=t
  # Future is excluded before a contradictory dependent field.
  target['game']='OTHER'
  bad('boundary.'+where+'.'+st,q,st)
q=deepcopy(cases['control.sample']['input']);q['candidate']['sample']['y']['game']='OTHER';bad('boundary.sample_pair',q)
q=deepcopy(cases['control.policy']['input']);q['policy']['y']['game']='OTHER';bad('boundary.policy_pair',q)
q=deepcopy(cases['control.policy']['input']);q['policy']['decision']='ABSTAIN';add('boundary.policy_abstain',q,{'state':'OBSERVED','decision':'ABSTAIN','queries/0/value':'3/8','queries/0/decision':'ABSTAIN'})
q=deepcopy(cases['RF-MD03.1']['input']);q['relation']['estimands']=['collective','collective'];add('control.empirical_estimand',q,original['boundary.FD10.equal_external']['expected'])
q=deepcopy(cases['RF-MD03.2']['input']);q['sources']['y']['input']['source']['estimand']='collective';add('control.hierarchy_estimand',q,original['FD-08.binomial']['expected'])
z=deepcopy(q);z['sources'].pop('y');bad('boundary.missing_external_child',z,'INCOMPLETE')
z=deepcopy(q);z['sources']['y']['input']['source']['estimand']=None;bad('boundary.missing_estimand',z,'INCOMPLETE')
z=deepcopy(q);z['sources']['y']['input']['source']['value']=2;z['sources']['y']['input']['candidate']['p']='1/2';bad('boundary.external_child_different',z)
z=deepcopy(cases['RF-MD03.2']['input']);z['candidate']['require_equal']=False;add('control.inactive_external_child',z,original['FD-08.binomial']['expected']|{'marginals/y/estimand':{'literal':'conditional'}})
# comparison supports numeric and states plus explicit literal string for marginal description.
write('casos_RF.json',cases)
write('impacto_RF.json',dict(areas=['fixed_sum MD-01 feasibility','contextual scope of relation/sample/policy','external law estimand when required'],regression='65 original/recent cases; 14 integrations; four historical detectors affected by policy and joint validation; no 722 or benchmark',mutations=['ignore fixed sum','disable relation context barrier','ignore external estimand']))

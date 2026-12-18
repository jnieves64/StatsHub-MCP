from pathlib import Path
from copy import deepcopy
import json
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def write(n,x):(W/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=True,indent=2),'utf8')
demo=read('demo/entrada_CT.json');old=read('casos.json')|read('casos_impacto.json')|read('casos_limites.json')
cases={}
def add(k,q,e):cases[k]=dict(input=deepcopy(q),expected=e)
def base(ind=False):return {'base/value':'5/2' if ind else '15','base/decision':'EMIT'}
def invalid(ind=False):return base(ind)|{'adjusted/state':'INVALID','adjusted/value':None,'adjusted/decision':'ABSTAIN','probability/context/state':'INVALID','probability/context/value':None,'probability/context/decision':'ABSTAIN'}
def change(n,path,value):
 q=deepcopy(demo[n]);r=q
 for k in path[:-1]:r=r[k]
 r[path[-1]]=value;return q
p=['context','team_samples','DIS-07','rows',0]
e=['candidate','effect'];pr=['candidate','probability','context']
q=change(0,p+['basis','team'],'Z');add('RF-CT01.1',q,invalid()|{'profiles/0/descriptors/T01/state':'INVALID','profiles/0/descriptors/T01/value':None})
q=change(0,e+['lineage_review','game'],'OTHER');add('RF-CT01.2',q,invalid())
q=change(0,e+['reference_proof','feature'],'T03');add('RF-CT01.3',q,invalid())
q=change(0,e+['reference_proof','unit'],'PLAYER_MATCH');add('RF-CT01.4',q,invalid())
q=change(1,['context','scenario','rival'],'Z');add('RF-CT01.5',q,invalid(True)|{'scenario/state':'INVALID','scenario/value':None})
prob_abstain=base()|{'adjusted/value':'18','adjusted/decision':'EMIT','probability/base/mean':'15','probability/base/decision':'EMIT','probability/context/mean':'18','probability/context/decision':'ABSTAIN'}
for i in range(3):prob_abstain[f'probability/context/queries/{i}/decision']='ABSTAIN'
q=change(0,pr+['decision'],'ABSTAIN');add('RF-CT02.1',q,prob_abstain)
q=change(0,pr+['decision'],'INVALID');add('RF-CT02.2',q,base()|{'adjusted/value':'18','adjusted/decision':'EMIT','probability/base/mean':'15','probability/base/decision':'EMIT','probability/context/state':'INVALID','probability/context/value':None,'probability/context/decision':'ABSTAIN'})
q=change(0,p+['weight'],0);q['context']['team_samples']['DIS-07']['rows'][0]['decision']='ABSTAIN'
zero=base()|{'profiles/0/descriptors/T01/value':'1/2','profiles/0/descriptors/T01/decision':'EMIT','profiles/0/descriptors/T01/mass':'1','profiles/0/descriptors/T01/ess':'1','matchup/descriptors/T01/value':'1/20','adjusted/factor':'11/10','adjusted/value':'33/2','adjusted/decision':'EMIT','probability/context/decision':'EMIT'}
add('RF-CT02.3',q,zero);q['context']['team_samples']['DIS-07']['rows'][0]['decision']='EMIT';add('control.zero_weight_emit',q,zero)
# Explicit historical basis identity matches the row rather than the target.
q=deepcopy(demo[0]);row=q['context']['team_samples']['DIS-07']['rows'][0]
row['basis'].update(id='basis-proof-1',game=row['id'],team=row['producer'],var=row['var'],unit='TEAM_MATCH',contract=row['contract'],period=row['period'],league=row['league'],season=row['season'],scale='fracci\u00f3n',end=row['end'])
good=base()|{'profiles/0/descriptors/T01/value':'11/20','adjusted/value':'18','adjusted/decision':'EMIT','probability/context/decision':'EMIT'}
add('control.historical_scope',q,good)
z=deepcopy(q);z['context']['team_samples']['DIS-07']['rows'][0]['basis']['game']='OTHER';add('boundary.basis_game',z,invalid())
z=deepcopy(q);z['context']['team_samples']['DIS-07']['rows'][0]['basis']['contract']='9.9';add('boundary.basis_version',z,invalid())
z=deepcopy(q);z['context']['team_samples']['DIS-07']['rows'][0]['basis'].update(available='2030-01-01T00:00:00Z',team='wrong');add('boundary.future_basis',z,base()|{'profiles/0/descriptors/T01/state':'INCOMPLETE','adjusted/state':'INCOMPLETE','probability/context/decision':'ABSTAIN'})
q=deepcopy(demo[0]);q['candidate']['effect']['reference_proof'].update(feature='T01',unit='fraction',scale='fraction',convention='REG-inclusive',team='A',game=q['objective']['game']);add('control.reference_scope',q,good)
q=change(0,e+['reference_proof','convention'],'other');add('boundary.reference_convention',q,invalid())
q=change(0,e+['lineage_review','estimand'],'conditional');add('boundary.lineage_estimand',q,invalid())
q=change(0,e+['lineage_review','effect_id'],'other');add('boundary.lineage_effect',q,invalid())
q=change(0,e+['lineage_review','producer_id'],'other');add('boundary.lineage_producer',q,invalid())
q=change(1,['context','scenario','cut'],'2030-01-01T00:00:00Z');add('boundary.scenario_cut',q,invalid(True))
q=change(1,['context','scenario','decision'],'INVALID');add('boundary.scenario_decision',q,invalid(True))
q=change(0,e+['lineage_review','decision'],'INVALID');add('boundary.lineage_decision',q,invalid())
q=change(0,e+['reference_proof','decision'],'INVALID');add('boundary.reference_decision',q,invalid())
q=change(0,p+['basis','decision'],'INVALID');add('boundary.basis_decision',q,invalid())
q=change(0,p+['decision'],'ABSTAIN');add('boundary.active_abstain',q,base()|{'profiles/0/descriptors/T01/decision':'ABSTAIN','adjusted/value':'18','adjusted/decision':'ABSTAIN','probability/context/decision':'ABSTAIN'})
q=change(0,p+['weight'],0);row=q['context']['team_samples']['DIS-07']['rows'][0];row.pop('basis');row.pop('decision',None);row.update(value=None,state='ABSENT');add('boundary.inactive_absent',q,zero)
q=change(0,p+['weight'],0);row=q['context']['team_samples']['DIS-07']['rows'][0];row.update(decision='INVALID',value='unneeded');row.pop('basis');add('boundary.inactive_malformed_value',q,zero)
q=change(0,p+['weight'],0);q['context']['team_samples']['DIS-07']['rows'][0]['basis']['team']='Z';add('boundary.inactive_identity',q,invalid())
q=change(0,p+['weight'],0);q['context']['team_samples']['DIS-07']['rows'][1]['weight']=0;add('boundary.no_mass',q,base()|{'profiles/0/descriptors/T01/state':'NOT_APPLICABLE','adjusted/state':'NOT_APPLICABLE','probability/context/decision':'ABSTAIN'})
q=change(0,['candidate','probability','base','decision'],'ABSTAIN');add('boundary.base_candidate_abstain',q,base()|{'adjusted/value':'18','adjusted/decision':'EMIT','probability/base/decision':'ABSTAIN','probability/base/mean':'15','probability/context/decision':'EMIT','probability/base/queries/0/decision':'ABSTAIN'})
q=change(0,['candidate','probability','base','decision'],'INVALID');add('boundary.base_candidate_invalid',q,base()|{'adjusted/value':'18','probability/base/state':'INVALID','probability/base/value':None,'probability/context/decision':'EMIT'})
q=deepcopy(demo[0]);q['policy']['decision']='ABSTAIN';add('boundary.policy_abstain',q,base()|{'adjusted/value':'18','adjusted/decision':'ABSTAIN','probability/base/decision':'ABSTAIN','probability/context/decision':'ABSTAIN'})
q=deepcopy(demo[0]);q['policy']['decision']='INVALID';add('boundary.policy_invalid',q,base()|{'adjusted/state':'INVALID','probability/base/state':'INVALID','probability/context/state':'INVALID'})
q=deepcopy(old['FT-02.base']['input']);r=q['samples']['relations']['DIS-02/DIS-01'];r.update(team='A',unit='TEAM_MATCH',numerator_contract='1.0',denominator_contract='1.0',var='DIS-02');add('control.relation_scope',q,old['FT-02.base']['expected'])
z=deepcopy(q);z['samples']['relations']['DIS-02/DIS-01']['team']='Z';add('boundary.relation_team',z,{'descriptors/T02/state':'INVALID'})
z=deepcopy(q);z['samples']['relations']['DIS-02/DIS-01']['denominator_contract']='2.0';add('boundary.relation_version',z,{'descriptors/T02/state':'INVALID'})
z=deepcopy(q);z['samples']['relations']['DIS-02/DIS-01']['decision']='INVALID';add('boundary.relation_decision',z,{'descriptors/T02/state':'INVALID'})
z=deepcopy(q)
for k in ('DIS-02','DIS-01'):z['samples'][k]['rows'][0].update(weight=0,value=None,state='ABSENT',decision='ABSTAIN')
add('boundary.pair_inactive',z,{'descriptors/T02/state':'OBSERVED','descriptors/T02/value':'7/10','descriptors/T02/decision':'EMIT','descriptors/T02/mass':'2'})
z=deepcopy(q);z['samples']['DIS-02']['rows'][0]['weight']=0;add('boundary.pair_weight_conflict',z,{'descriptors/T02/state':'INVALID'})
# Positive zero observed remains active.
z=change(0,p+['value'],0);z['context']['team_samples']['DIS-07']['rows'][0].update(state='ZERO',decision='ABSTAIN');add('boundary.observed_zero',z,{'profiles/0/descriptors/T01/value':'1/4','profiles/0/descriptors/T01/decision':'ABSTAIN','profiles/0/descriptors/T01/mass':'2'})
write('casos_RF.json',cases)
write('impacto_RF.json',dict(areas=['nested context accreditation','active decisions and weights'],historical='76 CT, 15 integration, all four historical detectors affected by selection/pair alignment/lineage/decision propagation; no CM/MI/MP suite or 722',mutations=['nested validation bypass','probabilistic candidate ABSTAIN elevation']))

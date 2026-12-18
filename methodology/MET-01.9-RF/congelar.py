from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
import json
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def put(n,x):(W/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=True,indent=2),'utf8')
demo=read('demo/entrada_probabilistica.json')
CM=deepcopy(demo[0]);MI=deepcopy(demo[4]);MI['source']['field']='projection'
O=CM['objective'];J=MI['objective'];T='2026-01-01T00:00:00Z'
def proof(**kw):return dict(source='synthetic',revision=1,available=T,**kw)
def rows(var,values,weights=(1,1),team='A',ids=None):
 ids=ids or ['H1','H2'][:len(values)]
 out=[]
 for i,(key,v,w) in enumerate(zip(ids,values,weights)):
  end=f'2025-12-{27+i}T18:00:00Z'
  out.append(dict(id=key,producer=team,var=var,season='S',league='L',contract='1.0',unit='TEAM_MATCH',period='REG',mode='original',stat='fracci\u00f3n' if var=='DIS-07' else 'eventos',value=v,state='ZERO' if v==0 else 'OBSERVED',weight=w,revision=1,source='synthetic',end=end,available=T,meta_time=T,f1='MATCH',conv='REG-inclusive',basis=proof(convention='REG-inclusive')))
 return dict(frame=ids,rows=out,available=T,convention='REG-inclusive')
def samples(team='A',values=None):
 v=values or ([0.6,0.5] if team=='A' else [0.4,0.5])
 return {'DIS-07':rows('DIS-07',v,team=team)}
def rel(n,d):return proof(numerator=n,denominator=d,component=True,convention='REG-inclusive')
def ratio(n,d,x,y,weights=(1,2),component=False):
 out={n:rows(n,x,weights),d:rows(d,y,weights)}
 if component:out['relations']={n+'/'+d:rel(n,d)}
 return out
def pr(s,team='A',o=O):return dict(action='profile',team=team,objective=o,samples=s,policy={'synthetic':True})
def matchup(a=None,b=None,o=O,relative=False):
 return dict(action='matchup',objective=o,team_samples=a or samples(),rival_samples=b or samples('B'),policy={'synthetic':True},relative=relative)
def effect(o,kind='linear',**kw):
 estimand='collective' if o['unit']=='TEAM_MATCH' else 'conditional'
 v=proof(id='tactical-possession',family='possession-hypothesis',kind=kind,var=o['var'],unit=o['unit'],team=o['team'],game=o['game'],contract=o['contract'],estimand=estimand,scale='eventos',stage='context',authorized=True,lineage_review=proof(complete=True,independent=True,nonenumerable='reviewed synthetic role and opposition inputs'),feature='T01',feature_scope='contrast')
 if o['unit']=='PLAYER_MATCH':v.update(player=o['player'],role=o['role'],regime=o['regime'])
 if kind=='linear':v.update(beta=2,beta_unit='inverse_fraction',reference=0,interval=['-1','1'],reference_proof=proof(scope='contrast',value=0))
 else:v.update(factor='6/5')
 return v|kw
def mp(model='MP-01',**kw):return proof(model=model,hypothesis=True,**kw)
def ev(ind=False,kind='linear'):
 data=MI if ind else CM;o=data['objective']
 e=effect(o,kind)
 ctx=dict(team_samples=samples(),rival_samples=samples('B'))
 if ind:ctx['scenario']=proof(player=o['player'],team=o['team'],game=o['game'],role=o['role'],regime=o['regime'],z=o['regime'],hypothetical=True,role_verified=True,minutes=60,unit='min',conv='nominal')
 model='MP-01' if ind else 'MP-02'
 c=dict(effect=e,probability={'base':mp(model,**({'r':2} if not ind else {})),'context':mp(model,estimand=e['estimand'],effect_id=e['id'],**({'r':2} if not ind else {}))})
 return dict(action='evaluate',objective=deepcopy(o),base=deepcopy(data['source']),context=ctx,candidate=c,policy={'synthetic':True},queries=[dict(op='pmf',k=0),dict(op='ge',k=2),dict(op='pmf',k=1)])
cases={}
def add(k,q,expected):cases[k]=dict(input=deepcopy(q),expected=expected)
def desc(k,s,id,value=None,state='OBSERVED',extra=None):
 expected={f'descriptors/{id}/state':state}
 if value is not None:expected[f'descriptors/{id}/value']=value
 if extra:expected.update(extra)
 add(k,pr(s),expected)
desc('FT-01.team',samples(),'T01','11/20')
add('FT-01.rival',pr(samples('B'),'B'),{'descriptors/T01/value':'9/20'})
s=samples();s['DIS-07']['rows'][0].pop('basis');desc('FT-01.missing_basis',s,'T01',state='INCOMPLETE')
s=samples();s['DIS-07']['rows'][0]['value']=1.5;desc('FT-01.domain',s,'T01',state='INVALID')
s=ratio('DIS-02','DIS-01',[80,35],[100,50],component=True)
desc('FT-02.base',s,'T02','3/4',extra={'descriptors/T02/mean_individual':'11/15'})
z=deepcopy(s);z['DIS-01']['rows'].pop();desc('FT-02.missing',z,'T02',state='INCOMPLETE')
z=deepcopy(s);z['DIS-02']['rows'][0]['value']=101;desc('FT-02.invalid',z,'T02',state='INVALID')
z=ratio('DIS-02','DIS-01',[0,35],[0,50],component=True);desc('FT-02.zero_pair',z,'T02','7/10')
z=ratio('DIS-02','DIS-01',[0,0],[0,0],component=True);desc('FT-02.zero_den',z,'T02',state='NOT_APPLICABLE')
desc('FT-03.intensity',ratio('OFF-01','DIS-01',[10,20],[200,400]),'T03','5')
desc('FT-03.unbounded',ratio('OFF-01','DIS-01',[3],[2]),'T03','150')
s=ratio('OFF-05','OFF-01',[6,8],[10,20],component=True);desc('FT-03.area',s,'T04','11/25')
z=deepcopy(s);z.pop('relations');desc('FT-03.uncredited',z,'T04',state='INCOMPLETE')
z=deepcopy(s);z['OFF-05']['rows'][0]['value']=11;desc('FT-03.subset',z,'T04',state='INVALID')
desc('FT-03.aerial',ratio('DEF-09','DEF-07',[4,6],[10,20],component=True),'T05','8/25')
for field,value in [('producer','C'),('var','OFF-01'),('period','H1'),('revision','bad')]:
 s=samples();s['DIS-07']['rows'][0][field]=value;desc('FT-04.'+field,s,'T01',state='INVALID')
s=samples();s['DIS-07']['rows'].append(s['DIS-07']['rows'][0]|dict(revision=2,available='2030-01-01T00:00:00Z',value='bad',weight='bad'));desc('FT-04.future',s,'T01','11/20')
s=samples();s['DIS-07']['rows'].append(deepcopy(s['DIS-07']['rows'][0]));desc('FT-04.identical',s,'T01','11/20',extra={'descriptors/T01/mass':'2'})
s=samples();s['DIS-07']['rows'].append(s['DIS-07']['rows'][0]|dict(value=.9));desc('FT-04.conflict',s,'T01',state='INVALID')
s=samples();s['DIS-07']['rows'][0]['id']=O['game'];s['DIS-07']['frame'][0]=O['game'];desc('FT-04.target',s,'T01',state='INVALID')
s=ratio('DIS-02','DIS-01',[80,35],[100,50],component=True);s['DIS-01']['rows'][0]['end']='2025-12-26T18:00:00Z';desc('FT-04.date',s,'T02',state='INVALID')
add('FT-05.delta',matchup(),{'descriptors/T01/value':'1/10'})
o=O|dict(team='B',rival='A',home=False);add('FT-05.reverse',matchup(samples('B'),samples(),o),{'descriptors/T01/value':'-1/10'})
s=samples('B',[0,0]);add('FT-05.zero_relative',matchup(b=s,relative=True),{'descriptors/T01/value':'11/20','descriptors/T01/relative/state':'NOT_APPLICABLE'})
q=matchup();q['rival_samples']['DIS-07']['rows'][0]['season']='other';add('FT-05.bad_context',q,{'descriptors/T01/state':'INVALID'})
q=ev(True);add('FT-06.role',q,{'base/value':'5/2','scenario/state':'OBSERVED','adjusted/value':'3'})
for k,kw,st in [('role_unknown',dict(role='other',role_verified=False),'INCOMPLETE'),('role_conflict',dict(role='other',role_verified=True),'INVALID'),('actual',dict(actual=True),'INVALID'),('U',dict(z='U'),'NOT_APPLICABLE'),('N',dict(z='N'),'NOT_APPLICABLE'),('Q',dict(z='Q'),'INCOMPLETE')]:
 q=ev(True);q['context']['scenario'].update(kw);add('FT-06.'+k,q,{'base/value':'5/2','scenario/state':st,'adjusted/state':st,'adjusted/decision':'ABSTAIN'})
q=ev();add('FT-07.linear',q,{'base/value':'15','adjusted/value':'18','adjusted/factor':'6/5'})
q=ev(kind='external');add('FT-07.external',q,{'adjusted/value':'18'})
q=ev();q['candidate']['effect']['beta']=0;add('FT-07.beta_zero',q,{'adjusted/value':'15','adjusted/factor':'1'})
for k,kw,st in [('invalid_factor',dict(kind='external',factor=0),'INVALID'),('nonfinite',dict(kind='external',factor='NaN'),'INVALID'),('range',dict(interval=['0','1/20']),'INCOMPLETE'),('missing_beta',dict(beta=None),'INCOMPLETE'),('missing_reference',dict(reference=None),'INCOMPLETE')]:
 q=ev();q['candidate']['effect'].update(kw);add('FT-07.'+k,q,{'base/value':'15','adjusted/state':st,'adjusted/decision':'ABSTAIN'})
q=ev(kind='external');q['base']=proof(kind='fixture',fixture_id='zero',model_id='FIXTURE',version='1.0',estimand='collective',scale='eventos',state='ZERO',value=0,decision='EMIT');add('FT-07.zero',q,{'adjusted/value':'0','adjusted/state':'ZERO'})
q=ev(True);add('FT-08.individual',q,{'adjusted/value':'3','adjusted/decision':'EMIT'})
for k,family in [('exposure','exposure'),('home','home'),('production','production'),('concession','concession')]:
 q=ev(k=='exposure',kind='external');q['candidate']['effect'].update(id='renamed-effect',family=family);add('FT-08.'+k,q,{'adjusted/state':'INVALID','adjusted/decision':'ABSTAIN'})
q=ev();q['candidate']['effect'].pop('lineage_review');add('FT-08.missing_lineage',q,{'adjusted/state':'INCOMPLETE'})
q=ev();q['candidate']['effect']['estimand']='conditional';add('FT-08.estimand',q,{'adjusted/state':'INVALID'})
q=ev();q['candidate']['effect']['scale']='fracci\u00f3n';add('FT-08.scale',q,{'adjusted/state':'INVALID'})
q=ev();q['base']['input']['minimum']=99;add('FT-08.abstain',q,{'base/decision':'ABSTAIN','adjusted/decision':'ABSTAIN','probability/context/decision':'ABSTAIN'})
q=ev();q['candidate']['effect']['feature']='T03';q['candidate']['effect']['kind']='external';q['candidate']['effect']['factor']='6/5';add('FT-08.same_variable',q,{'adjusted/state':'INVALID'})
q=ev(True);q['base']['field']='scenario';add('FT-09.mixed',q,{'base/value':'189/100','adjusted/state':'NOT_APPLICABLE'})
q=ev();q['objective']['var']='OFF-11';add('FT-09.continuous',q,{'adjusted/state':'NOT_APPLICABLE'})
q=ev();q['objective']['var']='DIS-04';add('FT-09.prop',q,{'adjusted/state':'NOT_APPLICABLE'})
q=ev(True);q['objective']['var']='TER-02';add('FT-09.ter02',q,{'adjusted/state':'NOT_APPLICABLE'})
with localcontext() as c:
 c.prec=80;e=(-D(3)).exp()
 add('FT-10.poisson',ev(True),{'probability/context/mean':'3','probability/context/variance':'3','probability/context/queries/0/value':{'approx':str(e)},'probability/context/queries/1/value':{'approx':str(1-4*e)}})
 add('FT-10.NB2',ev(),{'probability/context/mean':'18','probability/context/variance':'180','probability/context/queries/0/value':{'approx':'1/100'},'probability/context/queries/2/value':{'approx':'9/500'}})
q=ev();q['candidate']['probability']['context'].pop('r');add('FT-10.missing_r',q,{'adjusted/value':'18','probability/context/state':'INCOMPLETE','probability/base/mean':'15'})
q=ev();q['candidate'].pop('effect');add('FT-11.no_effect',q,{'base/value':'15','adjusted/state':'INCOMPLETE','probability/base/mean':'15'})
q=ev();q['candidate']['effect']['factor']=True;q['candidate']['effect']['kind']='external';add('FT-11.boolean',q,{'adjusted/state':'INVALID'})
q=ev();q['context']=[];add('FT-11.malformed',q,{'base/value':'15','adjusted/state':'INVALID'})
put('casos.json',cases);put('demo/entrada_CT.json',[ev(),ev(True),q if False else cases['FT-10.missing_r']['input']])
put('mapa_impacto.json',{'routes':'CT01-05, CM02, MI projection, MP01/02, actual CLI, facade/cache, four semantic mutations','historical':'722 documentary only; no full previous campaigns','tolerance':'exact rational; probability abs/rel 1e-10; MP interval also checked'})

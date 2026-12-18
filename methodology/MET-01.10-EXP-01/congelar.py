from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
import json
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def write(n,x):(W/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=True,indent=2),'utf8')
T='2026-01-01T00:00:00Z'
demo=read('demo/entrada_CT.json');prob=read('demo/entrada_probabilistica.json')
O=deepcopy(demo[0]['objective']);J=deepcopy(demo[1]['objective'])
def proof(**kw):return dict(source='synthetic',revision=1,available=T,**kw)
def objective(var='OFF-01',**kw):return O|dict(var=var)|kw
def fixture(o,model,mean,**p):
 return dict(kind='MP',input=dict(objective=o,source=proof(kind='fixture',fixture_id='FD',model_id='FIXTURE',version='1.0',estimand='collective' if o['unit']=='TEAM_MATCH' else 'conditional',scale='eventos',value=mean,state='ZERO' if F(mean)==0 else 'OBSERVED',decision='EMIT'),candidate=proof(model=model,hypothesis=True,**p),policy={'synthetic':True}))
def bern(o,p):return fixture(o,'MP-03',p,n=1,p=p,fixed=True)
def relation(x,y,kind,**kw):
 return proof(kind=kind,authorized=True,comparable=True,x=x,y=y,estimands=['collective' if x['unit']=='TEAM_MATCH' else 'conditional','collective' if y['unit']=='TEAM_MATCH' else 'conditional'],**kw)
def event(k=1):return dict(op='ge',k=k)
def events(x=1,y=1):return [dict(op=k,x=event(x),y=event(y)) for k in ('and','or','conditional')]
def req(x,y,rel,model,sources,queries=None,**kw):
 return dict(pair=dict(x=x,y=y),sources=sources,relation=relation(x,y,rel,**({'partition':True,'coverage':'partial'} if rel=='DISJOINT' else {'subset':True} if rel=='SUBSET' else {'equivalent':True} if rel=='IDENTICAL' else {})),candidate=proof(model=model,**kw),policy={'synthetic':True},queries=queries if queries is not None else events())
def ind():return proof(authorized=True,independent=True,estimands=['collective','collective'])
def setp(q,**kw):q=deepcopy(q);q['candidate'].update(kw);return q
def parent(o,model,mean,**kw):return fixture(o,model,mean,**kw)
def binom(q,p):return setp(q,binomial=proof(authorized=True,p=p,estimands=q['relation']['estimands']))
X=objective();Y=objective('DEF-01');SUB=objective('OFF-02');RIV=objective(team='B',rival='A',home=False)
def basic(model='MD-01',a='3/4',b='1/2'):return req(X,Y,'ASSOCIATION',model,dict(x=bern(X,a),y=bern(Y,b)))
cases={}
def add(k,q,e):cases[k]=dict(input=deepcopy(q),expected=e)
def state(s):return {'state':s,'decision':'ABSTAIN'}
def vals(*v):return {f'queries/{i}/value':x for i,x in enumerate(v)}
def bounds(*v):return {f'queries/{i}/bounds':list(x) for i,x in enumerate(v)}
q=basic();add('FD-01.bounds',q,bounds(('1/4','1/2'),('3/4','1'),('1/2','1'))|{'queries/0/value':None,'queries/0/decision':'ABSTAIN'})
add('FD-01.zero',basic(b='0'),{'queries/2/state':'NOT_APPLICABLE','queries/0/value':'0'})
add('FD-01.one',basic(a='1',b='1'),vals('1','1','1'))
q=req(X,SUB,'SUBSET','MD-01',dict(x=bern(X,'3/4'),y=bern(SUB,'1/2')));add('FD-02.subset',q,vals('1/2','3/4','1'))
q=req(X,SUB,'SUBSET','MD-01',dict(x=bern(X,'1/4'),y=bern(SUB,'1/2')));add('FD-02.contradiction',q,state('INVALID'))
q=req(X,X,'IDENTICAL','MD-01',dict(x=bern(X,'3/4'),y=bern(X,'3/4')));add('FD-02.identical',q,vals('3/4','3/4','1'))
def row(o,i,v,w,side):
 return proof(id=side+str(i),game='H'+str(i),end=f'2025-12-{20+i}T18:00:00Z',team=o['team'],rival=o['rival'],var=o['var'],unit=o['unit'],period=o['period'],contract=o['contract'],league=o['league'],season=o['season'],mode=o['mode'],convention='REG-inclusive',value=v,weight=w,state='ZERO' if v==0 else 'OBSERVED',decision='EMIT')
def empirical(y=Y,kind='ASSOCIATION'):
 rows={'x':[row(X,i,v,w,'x') for i,(v,w) in enumerate([(2,1),(4,1),(4,2)])],'y':[row(y,i,v,w,'y') for i,(v,w) in enumerate([(1,1),(1,1),(3,2)])]}
 return req(X,y,kind,'MD-02',{},events(4,3),sample=proof(frame=['H0','H1','H2'],rows=rows,convention='REG-inclusive'))
q=empirical();mom={'moments/mean_x':'7/2','moments/mean_y':'2','moments/var_x':'3/4','moments/var_y':'1','moments/cov':'1/2','moments/pearson':{'approx':'0.5773502691896257645091487805'},'ess':'8/3'}
add('FD-03.empirical',q,mom|vals('1/2','3/4','1')|{'mass/2,1':'1/4','mass/4,1':'1/4','mass/4,3':'1/2'})
z=deepcopy(q);z['candidate']['sample']['rows']['y'].reverse();add('FD-04.order',z,mom)
for k,field,val in [('third','team','C'),('variable','var','OFF-02'),('target','game',X['game'])]:
 z=deepcopy(q);z['candidate']['sample']['rows']['y'][0][field]=val;add('FD-04.'+k,z,state('INVALID'))
z=deepcopy(q);z['candidate']['sample']['rows']['y'].append(z['candidate']['sample']['rows']['y'][0]|dict(available='2030-01-01T00:00:00Z',revision=2,value='bad',weight='bad'));add('FD-04.future',z,mom)
z=deepcopy(q);z['candidate']['sample']['rows']['y'].pop(0);add('FD-04.missing',z,state('INCOMPLETE'))
z['policy']['common_sample']=True;add('FD-04.common',z,{'moments/mean_x':'4','decision':'EMIT'})
z=deepcopy(q);z['candidate']['sample']['rows']['x'].append(deepcopy(z['candidate']['sample']['rows']['x'][0]));add('FD-04.duplicate',z,mom)
z=deepcopy(q);z['candidate']['sample']['rows']['x'].append(z['candidate']['sample']['rows']['x'][0]|dict(value=3));add('FD-04.conflict',z,state('INVALID'))
z=deepcopy(q)
for s in ('x','y'):z['candidate']['sample']['rows'][s][0].update(weight=0,decision='ABSTAIN',value=None,state='ABSENT')
add('FD-04.inactive',z,{'moments/mean_x':'4','decision':'EMIT','ess':'9/5'})
z=deepcopy(q)
for r in z['candidate']['sample']['rows']['x']:r['value']=2
add('FD-04.constant',z,{'moments/cov':'0','moments/pearson_state':'NOT_APPLICABLE'})
q=empirical(RIV,'DISJOINT');q['queries']=[dict(op='sum',event=dict(op='pmf',k=k)) for k in (3,5,7)]
add('FD-05.sum',q,vals('1/4','1/4','1/2')|{'moments/mean_sum':'11/2','moments/var_sum':'11/4'})
z=empirical();z['queries']=q['queries'];add('FD-05.no_partition',z,{'queries/0/state':'NOT_APPLICABLE'})
q=setp(basic('MD-03'),independence=ind());add('FD-06.product',q,vals('3/8','7/8','3/4'))
add('FD-06.no_independence',basic('MD-03'),state('INCOMPLETE')|{'bounds_fallback/0/bounds':['1/4','1/2']})
z=deepcopy(q);z['sources']['x']['input']['source']['decision']='ABSTAIN';add('FD-06.abstain',z,{'decision':'ABSTAIN','queries/0/decision':'ABSTAIN'})
q=req(X,SUB,'SUBSET','MD-03',dict(x=fixture(X,'MP-01',2),y=fixture(SUB,'MP-01',1)),independence=ind());add('FD-06.forbidden',q,state('INVALID'))
q=req(X,SUB,'SUBSET','MD-03',dict(x=fixture(X,'MP-01',2),y=fixture(SUB,'MP-01',0)),independence=ind());add('FD-06.degenerate',q,{'queries/0/value':'0','queries/2/state':'NOT_APPLICABLE'})
q=req(X,RIV,'DISJOINT','MD-03',dict(x=bern(X,'1/2'),y=bern(RIV,'1/4')),queries=[dict(op='sum',event=dict(op='pmf',k=k)) for k in range(3)],independence=ind());add('FD-07.convolution',q,vals('3/8','1/2','1/8')|{'moments/mean_sum':'3/4','moments/var_sum':'7/16'})
z=deepcopy(q);z['queries'][1]['budget']=1;add('FD-07.budget',z,{'queries/0/value':'3/8','queries/1/state':'INCOMPLETE'})
z=deepcopy(q);z['relation']=relation(X,RIV,'ASSOCIATION');add('FD-07.not_disjoint',z,{'queries/0/state':'NOT_APPLICABLE'})
q=binom(req(X,SUB,'SUBSET','MD-04',dict(x=fixture(X,'MP-03',2,n=4,p='1/2',fixed=True)),[dict(op='pmf',x=2,y=1),dict(op='and',x=event(2),y=event()),dict(op='marginal',axis='y',event=event()),dict(op='conditional',x=event(2),y=event()),dict(op='pmf',x=1,y=2)]),'1/2')
add('FD-08.binomial',q,vals('3/16','143/256','175/256','143/175','0')|{'moments/mean_x':'2','moments/var_x':'1','moments/mean_y':'1','moments/var_y':'3/4','moments/cov':'1/2'})
for k,p in [('zero',0),('one',1)]:
 z=binom(q,p);add('FD-08.p_'+k,z,{'moments/mean_y':str(2*p),'moments/cov':str(p),'queries/4/value':'0'})
z=deepcopy(q);z['candidate'].pop('binomial');add('FD-08.missing_p',z,state('INCOMPLETE'))
add('FD-08.negative',binom(q,-1),state('INVALID'))
z=deepcopy(q);z['candidate']['binomial'].update(available='2030-01-01T00:00:00Z',p='bad');add('FD-08.future',z,state('INCOMPLETE'))
z=binom(req(X,SUB,'SUBSET','MD-04',dict(x=fixture(X,'MP-01',0)),[dict(op='pmf',x=0,y=0)]),'1/2');add('FD-08.parent_zero',z,vals('1'))
with localcontext() as ctx:
 ctx.prec=80
 z=binom(req(X,SUB,'SUBSET','MD-04',dict(x=fixture(X,'MP-01',2)),[dict(op='pmf',x=2,y=1),dict(op='marginal',axis='y',event=dict(op='pmf',k=0)),dict(op='and',x=event(2),y=event(),budget=1)]),'1/2')
 add('FD-09.poisson',z,{'moments/mean_y':'1','moments/var_y':'1','moments/cov':'1','queries/0/value':{'approx':str((-D(2)).exp())},'queries/1/value':{'approx':str((-D(1)).exp())},'queries/2/state':'INCOMPLETE'})
 z=binom(req(X,SUB,'SUBSET','MD-04',dict(x=fixture(X,'MP-02',2,r=2)),[dict(op='pmf',x=2,y=1)]),'1/2');add('FD-09.NB',z,{'moments/mean_y':'1','moments/var_y':'3/2','moments/cov':'2','queries/0/value':{'approx':'3/32'}})
# Equal means are not equal laws. Authentic MP-03 and MP-04.
rows=[proof(id='E0',x=0,w=1),proof(id='E2',x=2,w=1)]
z=req(X,X,'IDENTICAL','MD-01',dict(x=bern(X,'1'),y=fixture(X,'MP-04',1,rows=rows)));add('FD-10.same_mean',z,state('INVALID'))
for k,var,st in [('prop','DIS-04','NOT_APPLICABLE'),('xg','OFF-11','NOT_APPLICABLE'),('exp','EXP-01','NOT_APPLICABLE')]:
 z=basic();z['pair']['x']['var']=var;add('FD-11.'+k,z,state(st))
z=basic();z['relation']['authorized']=False;add('FD-11.unaccredited',z,state('INCOMPLETE'))
z=basic();z['pair']['y']['period']='H1';add('FD-11.period',z,state('INVALID'))
z=basic();z['sources']['x']['input']['source']['available']='2030-01-01T00:00:00Z';add('FD-11.future',z,state('INCOMPLETE'))
z=basic();z['policy']=None;add('FD-11.policy',z,{'decision':'ABSTAIN','queries/0/decision':'ABSTAIN'})
z=req(X,SUB,'ASSOCIATION','MD-01',dict(x=bern(X,'3/4'),y=bern(SUB,'1/2')));add('FD-11.bypass_subset',z,state('INVALID'))
z=basic();z['queries']=[dict(op='and',x=dict(op='range',a=2,b=1),y=event()),dict(op='and',x=event(True),y=event())];add('FD-12.bad_queries',z,{'queries/0/state':'INVALID','queries/1/state':'INVALID'})
# Real integration: use CT request, selecting Poisson contextual parent rather than the demo NB.
ct=deepcopy(demo[0]);ct['candidate']['probability']['context']['model']='MP-01';ct['candidate']['probability']['context'].pop('r',None)
cx=ct['objective'];cy=cx|dict(var='OFF-02');z=binom(req(cx,cy,'SUBSET','MD-04',dict(x=dict(kind='CT',input=ct,branch='context')),[dict(op='pmf',x=2,y=1),dict(op='pmf',x=1,y=2)]),'1/3')
with localcontext() as ctx:
 ctx.prec=80
 add('FD-13.context',z,{'marginals/x/mean':'18','moments/mean_y':'6','queries/0/value':{'approx':str(72*(-D(18)).exp())},'queries/1/value':'0'})
# Two authentic marginals on the same player/role: use MI projection for OFF-01 and a compatible fixture for another count.
mi=deepcopy(prob[4]);mi['source']['field']='projection';mi['candidate']['model']='MP-01';mi['candidate'].pop('parts',None);mi['candidate'].pop('exclusive',None);mi['candidate'].pop('complete',None)
j=mi['objective'];jy=j|dict(var='DEF-01');z2=req(j,jy,'ASSOCIATION','MD-01',dict(x=dict(kind='MP',input=mi),y=fixture(jy,'MP-01',1)))
add('FD-13.individual',z2,{'marginals/x/mean':'5/2','queries/0/value':None,'queries/0/decision':'ABSTAIN'})
write('casos.json',cases);write('demo/entrada_MD.json',[z if False else cases['FD-13.context']['input'],empirical(),setp(basic('MD-03'),independence=ind()),z2,basic('MD-03')])
write('impacto.json',dict(routes='MD01-04, real CM/CT/MI/MP calls, synthetic paired m.universe/sample, all 13 groups incl CLI, four mutants',historical='722 documentary only',precision='Fraction exact, Decimal intervals or float with bound <=1e-10'))

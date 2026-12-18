"""Independent mathematical oracle and case generation. No engine imports."""
from pathlib import Path
from copy import deepcopy
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json,hashlib
W=Path(__file__).resolve().parent
O=dict(team='A',rival='B',game='M0',league='L',season='S',home=True,var='OFF-01',period='REG',unit='TEAM_MATCH',contract='1.0',mode='original',asof='AS_KNOWN',start='2026-01-10T18:00:00Z',cut='2026-01-10T12:00:00Z')
T='2026-01-01T00:00:00Z'
def proof(**kw):return dict(source='synthetic',revision=1,available=T,**kw)
def source(mean,**kw):return proof(kind='fixture',value=mean,state='ZERO' if mean==0 else 'OBSERVED',decision='EMIT',scale='eventos',estimand='appearance',model_id='FIXTURE',version='1.0',fixture_id='FP',**kw)
def req(model,mean=2,**kw):return dict(objective=deepcopy(O),source=source(mean),candidate=proof(model=model,hypothesis=True,**kw),policy={'synthetic':True},queries=[dict(op='pmf',k=k) for k in range(5)]+[dict(op='ge',k=3),dict(op='range',a=1,b=2),dict(op='table',a=0,b=2)])
cases={}
def add(k,q,state='OBSERVED',mean=None,var=None,prob=None,decision=None,query_states=None):
 cases[k]=dict(input=deepcopy(q),expected=dict(state=state,mean=mean,variance=var,prob=prob or {},decision=decision,query_states=query_states or {}))
def change(q,section,**kw):
 q=deepcopy(q);q[section].update(kw);return q
with localcontext() as c:
 c.prec=85
 e=(-D(2)).exp()
 add('FP-01.base',req('MP-01'),mean=2,var=2,prob={'0':str(e),'1':str(2*e),'2':str(2*e),'5':str(1-5*e),'6':str(4*e),'7':str(5*e)})
 q=req('MP-01',0);q['queries']=[dict(op='pmf',k=0),dict(op='cdf',k=-1),dict(op='ge',k=-1),dict(op='pmf',k=-1)];add('FP-01.zero',q,'ZERO',0,0,{'0':1,'1':0,'2':1,'3':0})
 q=req('MP-02',r=2);add('FP-02.base',q,mean=2,var=4,prob={'0':'1/4','1':'1/4','2':'3/16','5':'5/16'})
 for k,v,st in [('missing',None,'INCOMPLETE'),('zero',0,'INVALID'),('negative',-1,'INVALID')]:add('FP-02.'+k,change(q,'candidate',r=v),st)
 add('FP-02.future',change(q,'candidate',available='2030-01-01T00:00:00Z',r='bad'),'INCOMPLETE')
 q=req('MP-03',n=4,p='1/2',fixed=True);add('FP-03.base',q,mean=2,var=1,prob={str(i):str(F(v,16)) for i,v in enumerate([1,4,6,4,1])})
 for k,v,st in [('noninteger',2.5,'INVALID'),('missing',None,'INCOMPLETE')]:add('FP-03.'+k,change(q,'candidate',n=v),st)
 add('FP-03.badp',change(q,'candidate',p=2),'INVALID');add('FP-03.contradiction',change(q,'source',value=3),'INVALID')
 for n,p,mu in [(0,None,0),(4,0,0),(4,1,4)]:add('FP-03.boundary.'+str(n)+str(p),req('MP-03',mu,n=n,p=p,fixed=True),'ZERO' if mu==0 else 'OBSERVED',mu,0)
 q=req('MP-03','1/2',n=4,p='1/2',fixed=True,basis=dict(numerator='DIS-02',denominator='DIS-01',eligible=True));q['objective']['var']='DIS-04';q['source']['scale']='fracci?n';q['queries']=[dict(op='ge',k='1/2'),dict(op='pmf',k='1/3')];add('FP-04.base',q,mean='1/2',var='1/16',prob={'0':'11/16','1':0})
 add('FP-04.zero',change(q,'candidate',n=0),'NOT_APPLICABLE')
 q['objective'].update(var='GK-06',unit='PLAYER_MATCH',player='J',role='keeper',regime='S');q['candidate'].pop('basis');add('FP-04.keeper',q,'INCOMPLETE')
 q['objective'].update(var='DIS-07',unit='TEAM_MATCH');add('FP-04.possession',q,'NOT_APPLICABLE')
 rows=[proof(id=str(i),x=x,w=w) for i,(x,w) in enumerate(zip([0,1,3],[1,2,1]))]
 q=req('MP-04','5/4',rows=rows);add('FP-05.base',q,mean='5/4',var='19/16',prob={'0':'1/4','1':'1/2','2':0,'3':'1/4'})
 add('FP-05.empty',change(q,'candidate',rows=[]),'INCOMPLETE')
 bad=deepcopy(q);bad['candidate']['rows'][0]['w']=-1;add('FP-05.weight',bad,'INVALID')
 future=deepcopy(q);future['candidate']['rows'].append(proof(id='future',x='malformed',w='bad')|{'available':'2030-01-01T00:00:00Z'});add('FP-05.future',future,mean='5/4',var='19/16')
 parts=[proof(id='S',z='S',weight='3/5',mean=3,model='MP-01',hypothesis=True),proof(id='B',z='B',weight='3/10',mean='3/10',model='MP-01',hypothesis=True),proof(id='U',z='U',weight='1/10')]
 q=req('MP-05','189/100',parts=parts,exclusive=True,complete=True,structural=True)
 add('FP-06.mix',q,mean='189/100',var='37449/10000',prob={'0':str(D('0.6')*(-D(3)).exp()+D('0.3')*(-D('0.3')).exp()+D('0.1'))})
 con=change(q,'candidate',conditional=True);con['source']['value']='21/10';add('FP-06.conditional',con,mean='21/10',var='93/25')
 for k,ps,st in [('mass',parts[:2],'INVALID'),('missing',[parts[0],parts[1]|{'mean':None},parts[2]],'INCOMPLETE'),('duplicate',[parts[0],parts[1]|{'id':'S'},parts[2]],'INVALID')]:add('FP-07.'+k,change(q,'candidate',parts=ps),st)
 add('FP-07.inactive',change(q,'candidate',parts=parts+[proof(id='unused',weight=0)]),mean='189/100',var='37449/10000')
 add('FP-07.incomplete',change(q,'candidate',complete=False),'INCOMPLETE')
 z=change(q,'candidate',parts=[parts[2]|{'weight':1}]);z['source'].update(value=0,state='ZERO');add('FP-07.none',z,'ZERO',0,0);add('FP-07.none_cond',change(z,'candidate',conditional=True),'NOT_APPLICABLE')
 for var in ('OFF-11','OFF-12','EXP-01','DIS-04'):add('FP-08.'+var,change(req('MP-01'),'objective',var=var),'NOT_APPLICABLE')
 add('FP-08.bound',change(req('MP-01'),'candidate',bound=4),'NOT_APPLICABLE')
 add('FP-08.rate',change(req('MP-01'),'source',estimand='rate'),'INVALID')
 for key in ('game','var','season','contract','period','regime'):add('FP-09.'+key,change(req('MP-01'),'source',**{key:'contradiction'}),'INVALID')
 add('FP-09.future',change(req('MP-01'),'source',available='2030-01-01T00:00:00Z',value='bad'),'INCOMPLETE')
 add('FP-09.abstain',change(req('MP-01'),'source',decision='ABSTAIN'),mean=2,var=2,decision='ABSTAIN')
 add('FP-09.policy',req('MP-01')|{'policy':{'synthetic':1}},'INVALID')
 # Independent Decimal recurrence starting at zero; no production functions.
 probs=[(-D(1000)).exp()]
 for k in range(1,1601):probs.append(probs[-1]*1000/k)
 q=req('MP-01',1000);q['queries']=[dict(op='pmf',k=1000),dict(op='cdf',k=1000),dict(op='ge',k=1100),dict(op='pmf',k=1500)]
 add('FP-11.large',q,mean=1000,var=1000,prob={'0':str(probs[1000]),'1':str(sum(probs[:1001])),'2':str(1-sum(probs[:1100])),'3':str(probs[1500])})
 q=req('MP-02',20,r='1/2');q['queries']=[dict(op='ge',k=100,budget=2),dict(op='pmf',k=0)]
 add('FP-11.budget',q,mean=20,var=820,prob={'1':str((D(1)/41).sqrt())},query_states={'0':'INCOMPLETE'})
 add('FP-12.badbudget',req('MP-01')|{'queries':[dict(op='pmf',k=1,budget=True)]},mean=2,var=2,query_states={'0':'INVALID'})
 add('FP-12.malformed',req('MP-01')|{'candidate':[]},'INVALID')
 # Conditional mixture variance: 2/3*3+1/3*.3 + 2/3*1/3*(2.7)^2=3.72
if __name__=='__main__':
 (W/'casos.json').write_text(json.dumps(cases,sort_keys=True,indent=2),encoding='utf8')

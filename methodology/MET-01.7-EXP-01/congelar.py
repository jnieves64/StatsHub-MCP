from previo import *
from copy import deepcopy
from fractions import Fraction as F
from itertools import count
now='2026-01-01T00:00:00Z';late='2026-01-12T00:00:00Z'
B,I,N='INVALID','INCOMPLETE','NOT_APPLICABLE'
def fixture(var='OFF-01',player='J1',team='A',role='punta',z='S'):
 rival='B' if team=='A' else 'A'
 o=dict(player=player,team=team,rival=rival,game='M0',league='L',season='S',home=team=='A',var=var,period='REG',unit='PLAYER_MATCH',mode='original',contract='1.0',start='2026-01-10T18:00:00Z',cut='2026-01-10T12:00:00Z',asof='AS_KNOWN',role=role,regime=z)
 proof=dict(source='synthetic',available=now,revision=1)
 scope={k:o[k] for k in ('team','game','league','season','var','period','mode','contract','cut','role','regime')}
 rows=[]
 for i,(x,t,w) in enumerate([(2,60,1),(4,90,2),(0,0,1),(None,None,1)],1):
  end=f'2026-01-0{i}T18:00:00Z'
  rows.append(dict(id='M'+str(i),player=player,team=team,league='L',season='S',var=var,period='REG',unit='PLAYER_MATCH',mode='original',contract='1.0',end=end,available=end,meta_time=end,source='synthetic',revision=1,role=role,z=[z,z,'U','Q'][i-1],x=x,state='OBSERVED' if x else 'NULL' if x==None else 'ZERO',t=t,precision='exact',conv='nominal',time_unit='min',w=w,total=5*x if x!=None else None,partition=True))
 branches={}
 for i,(key,prod,v) in enumerate([('P',team,16),('C','D',14),('b','C',12)],1):
  end=f'2026-01-0{i}T18:00:00Z'
  r=dict(id='T'+str(i),producer=prod,value=v,weight=1,end=end,available=end,meta_time=end,revision=1,source='sintético',state='OBSERVED',period='REG',league='L',f1='MATCH',var=var,season='S',contract='1.0',mode='original',unit='TEAM_MATCH',stat='eventos')
  if key=='C':r['against']=rival
  branches[key]=dict(rows=[r],mirror=key=='C',frame=[r['id']])
 exp=proof|dict(minutes=60,unit='min',conv='nominal',horizon=90,constant=True,role=role,period='REG')
 scen=proof|dict(exclusive=True,complete=True,structural=True,horizon=90,items=[proof|dict(id=s,z=s,role=role,t=t,p=p,rate=rate,constant=True,unit='min',conv='nominal') for s,t,p,rate in [('S',75,.6,3.6),('B',15,.3,1.8),('U',0,.1,None)]])
 return dict(objective=o,sample=dict(frame=['M1','M2','M3','M4'],rows=rows,available=now),exposure=exp,context=dict(reference=proof|scope|dict(branches=branches,model='CM-02',scale='eventos',alpha=.5),scenarios=scen),policy=dict(minimum=1))
def build():
 tests={}
 def add(i,key,a,**want):tests[f'FI-{i:02}.'+key]=deepcopy(dict(input=a,expected=want))
 a=fixture();r=a['sample']['rows']
 add(1,'base',a,history=F(10,3),ids=['M1','M2'],ess=F(9,5))
 add(2,'rate',a,rate=F(15,4),pooled=F(18,5),simple=F(7,2),projection=F(5,2),ha10=F(14,3))
 for j,(x,t,pr,st) in enumerate([(4,None,'exact',I),(1,0,'exact',B),(0,0,'exact',N),(0,0,'rounded',I)]):
  q=fixture();q['sample']['rows']= [r[0]|dict(x=x,state='ZERO' if not x else 'OBSERVED',t=t,precision=pr)]
  add(3,str(j),q,history=x,rate=st,projection=st)
 add(4,'ref',a,share=F(1,5),collective=15,contribution=3)
 for k,v in [('team','B'),('regime','B'),('cut',late),('scale','min')]:
  q=fixture();q['context']['reference'][k]=v;add(4,k,q,contribution=B,projection=F(5,2))
 for x in (0,2):
  q=fixture();q['sample']['rows']=[r[0]|dict(x=x,state='ZERO' if not x else 'OBSERVED',total=0)]
  add(4,'zero'+str(x),q,share=B if x else N)
 q=fixture();q['sample']['rows'][0]['total']=1;add(4,'conflict',q,share=B,valid_pairs=['M2'])
 add(5,'scenarios',a,scenario=F(189,100),appearance=F(9,10),conditional=F(21,10),minutes=F(99,2),means=[3,F(3,10),0])
 for key,v,goal in [('active',None,I),('sum',.5,B),('negative',-.1,B)]:
  q=fixture();q['context']['scenarios']['items'][0]['p']=v;add(6,key,q,scenario=goal)
 q=fixture();items=q['context']['scenarios']['items'];items.append(dict(id='extra',z='Q',p=0));add(6,'inactive',q,scenario=F(189,100))
 q['context']['scenarios']['items']=[items[2]|dict(p=1)];add(6,'none',q,scenario=0,conditional=N)
 q=fixture('DIS-04')
 for row,x,d in zip(q['sample']['rows'],[3,2],[4,6]):row.update(x=x/d,num=x,den=d,w=1,components=['DIS-02','DIS-01'])
 add(7,'passes',q,history=F(13,24),joint=F(1,2),projection=N,share=N)
 q=fixture('GK-06');add(7,'keeper',q,history=I)
 q=fixture('OFF-11');add(7,'model',q,history=I)
 model=dict(id='X',source='synthetic',version='v1',scale='eventos esperados')
 q['context']['model']=model
 for row in q['sample']['rows']:row.update(model=model)
 add(7,'model_ok',q,history=F(10,3),projection=N)
 proof=dict(id='F',available=now,source='synthetic',var='OFF-01',period='REG',role='punta',scale='eventos',estimand='appearance')
 q=fixture();q['sample']['rows'][1]['w']=1
 q['context']['factor']=proof|dict(value=1.25,origin='L',destination='L',effect='context',applied=[])
 add(8,'factor',q,adjusted=F(15,4))
 q['context']['factor']['applied']=['context'];add(8,'double',q,adjusted=B)
 for key,m,k,b,want in [('pure',0,1,2,2),('shrink',3,1,2,F(7,2)),('off',3,0,None,4),('missing',3,1,None,I)]:
  q=fixture();q['sample']['rows']=[r[1]|dict(w=3)]
  q['context']['prior']=proof|dict(mass=m,k=k,value=b,authorized=True)
  add(8,key,q,regularized=want,**({'regularized_decision':'ABSTAIN'} if key=='pure' else {}))
 for key,goal in [('ok',F(7,2)),('scale',B),('cycle',B),('missing',I),('inactive',2)]:
  q=fixture();q['context']['blend']=dict(parts=[proof|dict(id='first',value=2),proof|dict(id='second',value=None if key in ('missing','inactive') else 4,scale='min' if key=='scale' else 'eventos')],weights=[1,0] if key=='inactive' else [.25,.75],graph={'a':['a']} if key=='cycle' else {})
  add(9,key,q,blend=goal,**({'spread':F(3,4)} if key=='ok' else {}))
 for key,total,goal in [('valid',10,3),('excess',6,B),('duplicate',10,B),('team',10,B)]:
  q=fixture();q['context']['parts']=proof|dict(disjoint=True,team='A',game='M0',scenario='S',total=total,players=[dict(player='J1',team='A',value=3),dict(player='J1' if key=='duplicate' else 'J2',team='B' if key=='team' else 'A',value=4)])
  add(10,key,q,residual=goal,history=F(10,3))
 for key,change,goal in [('future',dict(available=late,end=None,x=-1,t=-1,role=None),F(10,3)),('goal',dict(var='OFF-08'),B),('team',dict(team='D'),B),('conflict',dict(x=7,revision=1),B),('target',dict(id='M0'),B)]:
  q=fixture();q['sample']['rows'].append(r[0]|dict(revision=2)|change);add(11,key,q,history=goal)
 for k in ['DIS-07','TER-02','EXP-01']:add(12,k,fixture(k),history=N)
 for j,x in enumerate([-1,True,'NaN',1.1,1]):
  q=fixture('DIS-04' if j>=3 else 'OFF-01');q['sample']['rows']=[q['sample']['rows'][0]|dict(x=x,num=1,den=1,components=['DIS-02','DIS-01'])]
  add(12,'domain'+str(j),q,history=1 if j==4 else B)
 add(13,'cache',a,history=F(10,3),api=True)
 add(13,'no_policy',a|dict(policy=None),history=F(10,3),history_decision='ABSTAIN')
 demo=[a,fixture('DIS-01','J2','B','lateral','B')]
 demo[1]['context'].pop('reference');demo[1]['exposure']['minutes']=15
 demo[1]['context']['scenarios']['items']= [demo[1]['context']['scenarios']['items'][1]|dict(p=.7),demo[1]['context']['scenarios']['items'][2]|dict(p=.3)]
 for j,q in enumerate(demo):add(14,str(j),q,history=F(10,3),contribution=I if j else 3,projection=F(5,8) if j else F(5,2))
 return tests,demo
if __name__=='__main__':
 tests,demo=build()
 put('fixtures.json',tests);put('demo_entrada.json',demo)
 print(len(tests))

from pre import *
from fractions import Fraction as F
import math
B,I,N='INVALID','INCOMPLETE','NOT_APPLICABLE'
t='2026-01-01T00:00:00Z';late='2026-01-11T00:00:00Z'
o=dict(team='A',rival='B',league='L',season='S',game='M0',home=True,period='REG',mode='original',contract='1.0',unit='TEAM_MATCH',var='OFF-01',asof='AS_KNOWN',start='2026-01-10T18:00:00Z',cut='2026-01-10T12:00:00Z',available=t,scale='equipo-encuentro')
proof=dict(id='SYN1',time=t,source='sintético',version='v1',scale='eventos',unit='encuentro',convention='REG',base='intentos',eligible=True,exclusive=True,complete=True,origin='L2',schema='intercept',link='log')
base=dict(o=o,p=16,c=14,b=12,alpha=F(1,2),minimum=1,eta=math.log(2),e=1,proof=proof,frame=dict(id='synthetic',game='M0',teams=['A','B'],time=t),mass=3,k=1,weights=[F(3,4),F(1,4)],x=16,y=10,rows={},source='sintético',state='OBSERVED',graph={'06':['02','03'],'05':['01']})
cases={};expect={}
def add(i,name,v,j=1,emit=True,**kw):
 key=f'PC-MC{i:02}.{name}'
 assert key not in cases
 a=base|kw
 if 'var' in a:a['o']=o|dict(var=a.pop('var'))
 cases[key]=dict(input=a,model=j)
 numeric=type(v)!=str
 expect[key]=dict(state=('ZERO' if v==0 else 'OBSERVED') if numeric else v,value=v if numeric else None,decision='EMIT' if numeric and emit else 'ABSTAIN',cause='política sintética' if numeric and emit else 'abstención' if numeric else v,compare='abs1e-9 rel1e-8' if j==4 else 'exacto')
def build():
 add(1,'control',16)
 for f in ['team','game','season','team game season','rival']:
  for label,val,ex in [('missing',None,I),('empty','',I),('malformed',42,B)]:
   add(1,label+f,ex,o=o|dict.fromkeys(f.split(),val))
 add(1,'unknown',I,o=o|dict(season='UNKNOWN'));add(1,'same',B,o=o|dict(rival='A'))
 for i,fields in [(2,[dict(season='X'),dict(contract='2'),dict(season='X',contract='2')]),(3,[dict(var='OFF-08'),dict(unit='PLAYER_MATCH'),dict(mode='commercial'),dict(stat='min')])]:
  for x in [16,4]:
   for j,f in enumerate([{}]+fields):add(i,str(x)+'-'+str(j),B if f else x,p=x,rows=f)
 for key,r,v in [('original',None,4),('future',dict(end=None,available=late),4),('period',dict(period='ET',available=late),4),('futuremeta',dict(meta_time=None,season='X',available=late),4),('conflict',dict(revision=1),B),('unknown',dict(available=None),I),('laterbad',dict(contract='X'),B)]:add(4,key,v,p=4,revision=r)
 for key,p,c,b in [('missing',16,None,None),('zero',0,None,None),('badC',16,-1,12),('badB',16,14,-1)]:
  for j,v in enumerate([p,15 if key=='badB' else B if key=='badC' else I,B if key.startswith('bad') else I],1):add(5,key+str(j),v,j,p=p,c=c,b=b)
 for a in (0,1):
  for z in (None,-1):
   for b in (None,12):add(6,str((a,z,b)),16 if a else 14,2,alpha=a,p=16 if a else z,c=z if a else 14,b=b)
 for j,(kw,v) in enumerate([(dict(alpha=2,c=None),B),(dict(alpha=None),I),(dict(alpha=1,p=-1),B),(dict(alpha=0,c=-1),B),(dict(b=0),N),(dict(b=None),I),(dict(b=-1),B)]):add(7,str(j),v,2 if j<4 else 3,**kw)
 for j,n in enumerate([-1,True,1.5,'NaN','Inf',None,2,1]):add(8,str(j),6,emit=j==7,p=6,partial=True,minimum=n)
 for k in ['DIS-07','GK-06']:
  for j in [1,2,4,5,6]:add(9,k+str(j),I,j,var=k,p=.5,c=.5,b=.5,proof=proof|dict(base=None,eligible=None,scale='fracción',link='logit'))
 pp=proof|dict(scale='fracción',link='logit')
 add(9,'joint',F(5,8),var='DIS-04',pairs=[[2,2,1],[3,6,1]],proof=pp,p=.75,c=None,b=None)
 for e in (1,3):add(10,'eta'+str(e),B if e==3 else F(1,2),4,var='DIS-04',eta=0,e=e,proof=pp)
 for v in [1.5,-.1,0,1]:add(10,str(v),v if v in [0,1] else B,var='DIS-04',p=v,proof=pp)
 for k in ('OFF-11','OFF-12'):
  for name,q,v in [('ok',{},F(3,2)),('missing',dict(version=None),I),('bad',dict(version='v2'),B),('future',dict(time=late),I)]:add(11,k+name,v,4,var=k,eta=math.log(1.5),proof=proof|dict(scale='eventos esperados')|q)
 for k in ('EXP-01','EXP-02'):add(12,k,B,4,var=k)
 for key in ('unit','convention'):add(12,key,I,4,proof=proof|{key:None})
 for e in (True,'NaN',1):add(12,str(e),2 if type(e)==int else B,4,e=e)
 for eta in [math.log(2),None]:
  for j,v in enumerate([16,15,F(56,3),2 if eta else I,15,F(191,12)],1):add(13,str(j)+str(bool(eta)),v,j,eta=eta)
 for key,q,v in [('ok',{},13),('future',dict(time=late),I),('absent',dict(complete=None),I),('unknown',dict(exclusive=None),I),('bad',dict(exclusive=False),B)]:add(14,key,v,0,proof=proof|q,values=[12,16])
 add(15,'pure',I,5,mass=0);add(15,'authorized',12,5,False,mass=0,authorization=proof);add(15,'zero',16,5,k=0,b=None)
 add(15,'negative',B,5,p=-1)
 for x,tags in [(-1,[]),(16,['home']),(16,[])]:add(15,str((x,tags)),B if x<0 or tags else F(88,5),0,x=x,tags=tags,factor=F(11,10))
 for key,q,v in [('ok',{},10),('empty',dict(origin=''),I),('bad',dict(origin='Z'),B),('var',dict(var='OFF-02'),B),('period',dict(period='ET'),B),('proof',dict(proof=None),I),('time',dict(time=None),I),('future',dict(time=late),I)]:
  add(16,key,v,0,x=8,transfer=dict(origin='L2',target='L',period='REG',var='OFF-01',time=t,proof=proof,factor=F(5,4))|q)
 add(16,'missing',I,6,b=None);add(16,'badmix',B,6,component_scale='X');add(16,'inactive',15,6,b=None,weights=[1,0]);add(16,'cycle',B,6,graph={'06':['06']})
 for x in [-18,'NaN',True,None,0]:add(17,str(x),I if x==None else 10 if x==0 else B,0,x=x)
 for x,y in [(-2,-3),(-1,0),(0,-1),(2,3),(3,2),(2,2)]:add(18,str((x,y)),x-y if x>=y>=0 else B,0,x=x,y=y)
 for k,f in enumerate([{},dict(team='D'),dict(team='A'),dict(rival='D')]):add(19,str(k),B if f else 26,0,other=f)
 for key in 'league season home cut period mode contract scale'.split():add(20,key,B,0,other={key:True if key=='home' else 'X'})
 add(20,'ok',26,0)
 for k in ['DIS-04','OFF-11']:add(20,k,N,0,var=k)
 return cases,expect
if __name__=='__main__':
 a,b=build()
 save('fixtures_correctivos.json',a);save('expectativas_correctivas.json',b)
 print(len(a))

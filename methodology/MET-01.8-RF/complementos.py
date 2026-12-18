from congelar import cases,req,proof,change,add,F,D,localcontext
from pathlib import Path
import json
W=Path(__file__).resolve().parent
original=set(cases)
q=req('MP-01');q['queries']=[dict(op='cdf',k=i) for i in range(4)]+[dict(op='ge',k=3),dict(op='range',a=2,b=1),dict(op='pmf',k=True)]
with localcontext() as c:
 c.prec=85;e=(-D(2)).exp()
 add('FP-10.monotonic',q,mean=2,var=2,prob={'0':str(e),'1':str(3*e),'2':str(5*e),'3':str(D(19)/3*e),'4':str(1-5*e)},query_states={'5':'INVALID','6':'INVALID'})
 # Independent NB half-integer coefficient C(2k,k)/4^k.
 from math import comb
 p=D(1)/41
 value=p.sqrt()
 tail=1-sum(D(comb(2*k,k))/D(4**k)*value*(1-p)**k for k in range(100))
 q=req('MP-02',20,r='1/2');q['queries']=[dict(op='ge',k=100),dict(op='pmf',k=100)]
 add('FP-11.nbwide',q,mean=20,var=820,prob={'0':str(tail),'1':str(D(comb(200,100))/D(4**100)*value*(1-p)**100)})
q=req('MP-01');q['queries']=[dict(op='pmf',k=2,tolerance=0),dict(op='pmf',k=2,budget=0),dict(op='pmf',k=2,tolerance='NaN')]
add('FP-12.resources',q,mean=2,var=2,query_states={'0':'INVALID','1':'INVALID','2':'INVALID'})
add('FP-08.ter02',change(req('MP-01'),'objective',var='TER-02',unit='PLAYER_MATCH',player='J',role='P',regime='S'),'NOT_APPLICABLE')
add('FP-09.no_policy',req('MP-01')|{'policy':None},mean=2,var=2,decision='ABSTAIN')
add('FP-09.retrospective',change(req('MP-01'),'objective',asof='RETROSPECTIVE'),mean=2,var=2,decision='ABSTAIN')
q=req('MP-05','1/2',exclusive=True,complete=True,conditional=True,parts=[proof(id='S',z='S',weight='1/2',mean='1/2',model='MP-03',hypothesis=True,n=4,p='1/2',fixed=True,basis=dict(eligible=True,numerator='DIS-02',denominator='DIS-01')),proof(id='U',z='U',weight='1/2')]);q['objective']['var']='DIS-04';q['source']['scale']='fracci\u00f3n';q['queries']=[dict(op='ge',k='1/2')]
add('FP-07.proportion_conditional',q,mean='1/2',var='1/16',prob={'0':'11/16'})
add('FP-07.proportion_unconditional',change(q,'candidate',conditional=False),'NOT_APPLICABLE')
q=req('MP-02',0,r=None);add('FP-02.degenerate',q,'ZERO',0,0,prob={'0':1,'5':0})
add('FP-02.degenerate_bad',change(q,'candidate',r=-1),'INVALID')
if __name__=='__main__':(W/'casos_adicionales.json').write_text(json.dumps({k:v for k,v in cases.items() if k not in original},sort_keys=True,indent=2),'utf8')

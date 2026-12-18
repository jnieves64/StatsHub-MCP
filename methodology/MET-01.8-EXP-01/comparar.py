from fractions import Fraction as F
from decimal import Decimal
from math import isclose
def check(case,out):
 e=case['expected']; errors=[]
 def eq(name,actual,expected):
  if actual!=expected:errors.append([name,actual,expected])
 def num(name,a,b,rare=False):
  try:
   x,y=float(F(a)),float(F(b))
   if not isclose(x,y,rel_tol=1e-6 if rare else 1e-10,abs_tol=0 if rare else 1e-10):errors.append([name,a,b])
  except (ValueError,TypeError,OverflowError,ZeroDivisionError):errors.append([name,a,b])
 eq('state',out['state'],e['state'])
 if e['state'] not in ('ZERO','OBSERVED'):eq('no emission',out['decision'],'ABSTAIN')
 if e['decision']:eq('decision',out['decision'],e['decision'])
 for k in ('mean','variance'):
  if e[k] is not None:num(k,out.get(k),e[k])
 for idx,value in e['prob'].items():
  result=out['queries'][int(idx)]
  actual=result.get('value')
  num('query '+idx,actual,value,rare=0<abs(float(F(value)))<1e-10)
 for idx,state in e['query_states'].items():eq('query state '+idx,out['queries'][int(idx)]['state'],state)
 return errors

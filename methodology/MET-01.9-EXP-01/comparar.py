from fractions import Fraction as F
from decimal import Decimal as D,localcontext
def lookup(obj,path):
 for k in path.split('/'):obj=obj[int(k)] if isinstance(obj,list) else obj[k]
 return obj
def check(case,out):
 errors=[]
 for k,expect in case['expected'].items():
  try:
   actual=lookup(out,k)
   if isinstance(expect,dict) and 'approx' in expect:
    target=F(expect['approx']);passed=abs(F(str(actual))-target)<=F(1,10**10)
    if passed:
     q=lookup(out,k.rsplit('/',1)[0]);passed=abs(F.from_float(actual)-target)<=F(q['error'])+F(1,10**75)
   elif isinstance(expect,str) and expect not in ('OBSERVED','ZERO','INCOMPLETE','INVALID','NOT_APPLICABLE','EMIT','ABSTAIN'):
    passed=F(str(actual))==F(expect)
   else:passed=actual==expect
   if not passed:errors.append([k,actual,expect])
  except (ValueError,KeyError,TypeError,IndexError,ZeroDivisionError) as e:errors.append([k,type(e).__name__,str(e)])
 return errors

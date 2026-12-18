from fractions import Fraction as F
def lookup(obj,path):
 for k in path.split('/'):obj=obj[int(k)] if isinstance(obj,list) else obj[k]
 return obj
def check(c,out):
 errors=[]
 for path,expected in c['expected'].items():
  try:
   v=lookup(out,path)
   if isinstance(expected,dict) and 'approx' in expected:
    err=abs(F(str(v))-F(expected['approx']))
    passed=err<=F(1,10**10)
    if path.startswith('queries/'):
     q=lookup(out,path.rsplit('/',1)[0]);passed=passed and abs(F.from_float(v)-F(expected['approx']))<=F(q['error'])+F(1,10**75)
   elif isinstance(expected,list):passed=len(v)==len(expected) and all(F(a)==F(b) for a,b in zip(v,expected))
   elif isinstance(expected,str) and expected not in ('OBSERVED','ZERO','INCOMPLETE','INVALID','NOT_APPLICABLE','EMIT','ABSTAIN'):
    passed=F(v)==F(expected)
   else:passed=v==expected
   if not passed:errors.append([path,v,expected])
  except (ValueError,KeyError,TypeError,IndexError,ZeroDivisionError) as e:errors.append([path,type(e).__name__,str(e)])
 return errors

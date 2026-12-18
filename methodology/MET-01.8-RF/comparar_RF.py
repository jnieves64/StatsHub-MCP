"""Independent check for frozen RF expectations; no engine import."""
from comparar import check
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
def rfcheck(key,c,out):
 errors=check(c,out)
 if c['expected']['state'] in ('INVALID','INCOMPLETE','NOT_APPLICABLE') and out.get('value') is not None:errors.append(['non-null rejected value',out['value']])
 if key=='RF-MP01.1':
  with localcontext() as ctx:
   ctx.prec=220
   for k,ref in c['expected']['prob'].items():
    q=out['queries'][int(k)]
    if q['state']=='INCOMPLETE' and q['decision']=='ABSTAIN' and q['value'] is None:
     errors=[e for e in errors if e[0]!='query '+k];continue
    if q.get('value') is None:errors.append(['missing probability',k]);continue
    err=D(q['error']);actual=D.from_float(q['value'])
    if abs(actual-D(ref))>err or err>D('1e-12'):errors.append(['dishonest interval',k,str(actual),str(err)])
 if key=='control.future_exclusion' and out.get('parameters',{}).get('excluded')!=['0']:errors.append(['missing exclusion',out.get('parameters')])
 if key=='RF-MP03.1' and any(q['decision']!='ABSTAIN' for q in out['queries']):errors.append(['query elevated'])
 return errors

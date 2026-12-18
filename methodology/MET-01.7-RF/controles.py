from fractions import Fraction as F
def check(k,expect,out):
 results=out['results'];diagnostic=out['diagnostic']
 for name,r in results.items():
  assert r['model_id'] and r['estimand_id'] and r['decision'] in ('EMIT','ABSTAIN') and r['cause']
  if r['state'] in ('OBSERVED','ZERO'):
   assert F(r['value'])>=0 and (not F(r['value']))==(r['state']=='ZERO')
   if r['unit']=='fracción':assert F(r['value'])<=1
  else:assert r['state'] in ('INVALID','NOT_APPLICABLE','INCOMPLETE') and r['value'] is None and r['decision']=='ABSTAIN'
 for field,e in expect.items():
  if field=='api':continue
  if field=='ha10':v=out['audit_ha10']
  elif field.endswith('_decision'):v=results[field[:-9]]['decision']
  elif field in results:
   r=results[field];v=r['value'] if r['value']!=None else r['state']
  else:v=diagnostic[field]
  if field=='means':assert [F(x) for x in v]==list(map(F,e))
  elif isinstance(e,list) or e in ('INVALID','NOT_APPLICABLE','INCOMPLETE','ABSTAIN'):assert v==e,(field,v,e)
  else:assert F(v)==F(e),(field,v,e)
 if k=='FI-04.ref':
  assert diagnostic['reference']['origin']=='RF' and diagnostic['reference']['model']=='CM-02'
  assert all(len(diagnostic['reference'][f])==64 for f in ('objective_id','config_id','materialization_id'))
 if k=='FI-01.base':assert diagnostic['excluded']=={'M3':'U','M4':'Q'}
 if k.startswith('FI-14'):assert '0' in diagnostic['means'] and results['history']['decision']=='EMIT'

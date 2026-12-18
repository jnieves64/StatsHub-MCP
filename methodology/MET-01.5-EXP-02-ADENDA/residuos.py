from casos import *
from copy import deepcopy
import os
def evaluate():
 base=run(rows)
 result={}
 def inspect(name,records):
  before=deepcopy(records)
  obj=run(records)
  assert before==records
  if isinstance(obj,str):result[name]=obj;return
  g=obj['diagnostics'];p=obj['profile'];a=g['originals']['0']
  result[name]=dict(es=g['es'],pairs=g['pairs'],coverage=g['coverage'],production=g['excluded_x'],minutes=g['minutes'],excluded=g['excluded_m'],state=g['diagnostic'].get('0'),opportunity=g['opportunity_coverage'],conflict=g['contradictions'],valid=p['cobertura']['conjuntos'][2],requested=p['cobertura']['conteos'][0],mean=p['procedimientos']['ED-02.01']['valor'],values=p['procedimientos']['ED-04.01']['valor'],original=[a[k] for k in ('z','x','t','unit','conv')],same=obj==base,sample=obj['sample'],identities=[o['hm'] for o in obj['outputs']],linked=p['sample_id']==obj['sample'])
 inspect('normal',rows)
 def first(k,r):inspect(k,[r]+rows[1:])
 for field,wrong in [('unit','s'),('conv','elapsed')]:
  r=rows[0].copy();r.pop(field)
  if field=='unit':r['t']=3600
  first('missing_'+field,r)
  first('late_'+field,rows[0]|{field+'_available':future['available']})
  first('wrong_'+field,rows[0]|{field:wrong})
 first('precision',rows[0]|dict(precision='unknown'))
 for k,r in [('future',future|dict(frame_time=future['available'])),('noend',future|dict(frame_time=future['available'],end=None)),('late_end',future|dict(end=future['available'],available=None,frame_time=None))]:
  inspect(k,rows+[r]);inspect(k+'_reverse',([r]+rows)[::-1])
 inspect('live',rows+[new,new|dict(x=9)])
 first('no_date',rows[0]|dict(available=None))
 first('frames',rows[0]|dict(frame_time='2025-12-05T00:00Z'))
 for z in ['U','N','Q']:first(z,rows[0]|dict(x=5,z=z))
 return result
if __name__=='__main__':
 out=dict(residual=evaluate(),pid=os.getpid())
 if sys.argv[1]!='original':
  import prueba
  out['pc']=[case(i) for i in range(1,9)]
  out['legacy'],out['profile']=prueba.test()
 save(sys.argv[1]+'.json',out)

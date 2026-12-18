from congelar import *
import individual as api
def evaluate(k,a,facade):
 a=deepcopy(a)
 for r in a['sample']['rows']:
  if r['x']=='NaN':r['x']=float('nan')
 out=api.estimate_individual(**a);out2=facade.estimate(**a)
 assert dump(out)==dump(out2)
 out2['results'].clear()
 assert facade.estimate(**a)==out
 if k=='FI-13.cache':
  b=deepcopy(a);b['sample']['rows'].reverse()
  assert facade.estimate(**b)==out
  for f in ('cut','parameter'):
   b=deepcopy(a)
   if f=='cut':b['objective']['cut']='2026-01-10T11:00:00Z'
   else:b['exposure']['minutes']=45
   assert facade.estimate(**b)['config_id']!=out['config_id']
 if k=='FI-02.rate':
  c=api.rf.exposure()['fe7']
  assert c[:3]==['AB',7,135] and c[4]==F(1,2)
  out['audit_ha10']=str(c[3])
 return out
if __name__=='__main__':
 tag=sys.argv[1];cache=api.Facade();out={};errors={}
 for k,t in (read('fixtures.json')|read('impacto.json')).items():
  try:
   v=evaluate(k,t['input'],cache)
   out[k]=v
   from controles import check
   check(k,t['expected'],v)
  except Exception as e:
   import traceback
   errors[k]=[type(e).__name__,str(e)[:120],[(Path(x.filename).name,x.lineno) for x in traceback.extract_tb(e.__traceback__)]]
 put(tag+'.json',out);put(tag+'_log.json',dict(pid=os.getpid(),errors=errors))
 print(tag,len(out),len(errors),list(errors.items())[:3],sha(dump(out).encode()))

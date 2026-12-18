from comprobar import root, Facade,run
from controles import check
from copy import deepcopy
from pathlib import Path
import json,types
import individual as engine
def evaluate(key,case,dates):
 a=deepcopy(case['input'])
 for r in a['sample']['rows']:
  if r['x']=='NaN':r['x']=float('nan')
  if dates:r['total_available']=r['available']
 if dates and a['context'].get('model'):
  model=a['context']['model']
  model['available']=a['sample']['available']
  for r in a['sample']['rows']:
   if r.get('model'):r['model']['available']=model['available']
 facade=Facade()
 out=facade.estimate(**a)
 assert out==engine.estimate_individual(**a)
 if key=='FI-02.rate':out['audit_ha10']=str(engine.rf.exposure()['fe7'][3])
 try:check(key,case['expected'],out)
 except (AssertionError,ValueError) as err:return dict(ok=False,error=str(err))
 return dict(ok=True)
HIST=[(("if m.utc(av)>m.utc(o['cut']): # FUTURE", 'if False: # FUTURE'), ['FI-11.future', 'history', 'INVALID']), (("t=r.get('t')\n   if r.get('precision')", "t=r.get('t') or 0\n   if r.get('precision')"), ['FI-03.0', 'rate', 'INVALID']), (("if any(v.get('p')==None for v in items):return I", "if any(v.get('p')==None for v in items):\n  for item in items:\n   if item.get('p') is None:item['p']=1-sum(frac(v['p']) for v in items if v.get('p')!=None)"), ['FI-06.active', 'scenario', 'OBSERVED']), (('def collective(o,q,d):', "def collective(o,q,d):\n q=q|dict(scale=cat[o['var']]['unidad'])"), ['FI-04.scale', 'contribution', 'OBSERVED'])]
def main():
 cases=json.loads((root/'historicos.json').read_bytes())
 regs={k:{label:evaluate(k,v,dates) for label,dates in [('original',False),('disponibilidad_explicita',True)]} for k,v in cases.items()}
 fixed=json.loads((root/'casos.json').read_bytes())
 keeper=deepcopy(fixed['compatible.keeper']['input'])
 for row in keeper['sample']['rows'][:2]:row['x']=0.5
 positive=Facade().estimate(**keeper)['results']['conditional']
 assert (positive['value'],positive['decision'],positive['n'])==('1/2','EMIT',2)
 changes=[("if any(key in q and q[key]!=o[key] for key in CONTEXT_KEYS):return B","if False:return B","RF-MI01.player"),("if I in statuses and any","if False and any","RF-MI03"),("return when(q.get('available'),o['cut']) or context_error","return (None if 'scale' in q and 'version' in q else when(q.get('available'),o['cut'])) or context_error","RF-MI04.OFF-11"),("basis=v.get('basis',q.get('basis'))","basis=v.get('basis',q.get('basis')) or dict(var=o['var'],contract=o['contract'],eligible=True,numerator='GK-01',denominator='GK-03',source='default',available=o['cut'])","RF-MI05"),("if s is None:","if False:","RF-MI06")]
 source=(root/'demo/individual.py').read_text('utf8');det={}
 for old,new,k in changes:
  assert source.count(old)==1
  mod=types.ModuleType('isolated');mod.__file__=engine.__file__
  exec(compile(source.replace(old,new),'mutacion','exec'),mod.__dict__)
  c=fixed[k];r=mod.estimate_individual(**c['input'])['results'][c['field']]
  actual=r['value'] if r['value'] is not None else r['state']
  det[k]=dict(detected=(actual,r['decision'],r['n'] if c['n']!=None else None)!=(c['value'],c['decision'],c['n']),obtained=r)
 for (old,new),(k,field,anticipated) in HIST:
  a=deepcopy(cases[k]['input'])
  for row in a['sample']['rows']:row['total_available']=row['available']
  mod=types.ModuleType('isolated');mod.__file__=engine.__file__
  assert source.count(old)==1
  exec(compile(source.replace(old,new),'mutacion','exec'),mod.__dict__)
  base=Facade().estimate(**a)['results'][field]
  bad=mod.estimate_individual(**a)['results'][field]
  det[k]=dict(detected=any(bad[f]!=base[f] for f in ('state','value','decision')),anticipated=anticipated,obtained=bad,base=base)
 print(json.dumps(dict(regresiones=regs,detectores=det,porteria_suficiente=positive,correctivos=run()),sort_keys=True,ensure_ascii=True))
if __name__=='__main__':main()

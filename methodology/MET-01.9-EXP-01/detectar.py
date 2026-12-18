from pathlib import Path
import sys,json,types
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W/'demo'))
import contexto_tactico as ct
from comparar import check
def run():
 cases=json.loads((W/'casos.json').read_bytes())|json.loads((W/'casos_impacto.json').read_bytes())
 src=(W/'demo/contexto_tactico.py').read_text('utf8')
 mutations=[
 ('M1','FT-04.future_valid',"if r.get('available') and mp.mi.when(r['available'],o['cut'])==I:\n   future.append(r.get('id'));continue","if r.get('available') and mp.mi.when(r['available'],o['cut'])==I:\n   r=r|{'available':o['cut']}"),
 ('M2','FT-04.date',"need(m.utc(r['end'])==m.utc(t['end']) and w==nonneg(t['weight']))","need(w==nonneg(t['weight']))"),
 ('M3','FT-08.exposure',"need(e['family'] not in ln['families'] and e['family'] not in ln['tags'] and e['id'] not in ln['tags'])","need(True)"),
 ('M4','FT-08.abstain',"[base['decision'],selected['decision'],e.get('decision','EMIT')","['EMIT',selected['decision'],e.get('decision','EMIT')")]
 out={}
 for mid,k,old,new in mutations:
  assert src.count(old)==1,(mid,old)
  c=cases[k];base=ct.dispatch(**c['input']);assert not check(c,base)
  module=types.ModuleType('isolated');module.__file__=ct.__file__
  exec(compile(src.replace(old,new),'mutation','exec'),module.__dict__)
  bad=module.dispatch(**c['input']);errs=check(c,bad)
  if mid=='M1':semantic=bad['descriptors']['T01']['state']=='OBSERVED' and bad['descriptors']['T01']['value']!=base['descriptors']['T01']['value']
  elif mid=='M2':semantic=bad['descriptors']['T02']['state']=='OBSERVED'
  elif mid=='M3':semantic=bad['adjusted']['state']=='OBSERVED'
  else:semantic=bad['adjusted']['decision']=='EMIT' and bad['probability']['context']['decision']=='EMIT'
  out[mid]=dict(detected=bool(errs) and semantic,case=k,input=c['input'],expected=c['expected'],base=base,mutated=bad,errors=errs,changes=[old,new])
 return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,ensure_ascii=True))

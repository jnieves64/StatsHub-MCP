from previo import *
import types,subprocess
src=(J/'individual.py').read_text('utf8')
edits=[("if m.utc(av)>m.utc(o['cut']): # FUTURE","if False: # FUTURE"),("t=r.get('t')\n   if r.get('precision')","t=r.get('t') or 0\n   if r.get('precision')"),("if any(v.get('p')==None for v in items):return I","if any(v.get('p')==None for v in items):\n  for item in items:\n   if item.get('p') is None:item['p']=1-sum(frac(v['p']) for v in items if v.get('p')!=None)"),("if q['scale']!=cat[o['var']]['unidad']:return B","if False:return B")]
if False:
 assert not read('P1_log.json')['errors']
 out=[]
 for j in range(4):
  v=json.loads(subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(J/'inicio.py'),'mutar_replay.py',str(j)]))
  print(v['case'],v['obtained']['state'],v['obtained']['value'])
  assert src==(J/'individual.py').read_text('utf8')
  out.append(v)
 put('ronda_inicial.json',out)
else:
 j=3;a,b=("def collective(o,q,d):","def collective(o,q,d):\n q=q|dict(scale=cat[o['var']]['unidad'])");assert src.count(a)==1
 alt=src.replace(a,b);m=types.ModuleType('mi_mut');m.__file__=str(J/'individual.py')
 exec(compile(alt,'mi_mut','exec'),m.__dict__)
 k,f,anticipated=read('riesgos.json')['mutantes'][j];case=read('fixtures.json')[k]
 base=read('P1.json')[k]['results'][f];bad=m.estimate_individual(**case['input'])['results'][f]
 detected=(bad['state'],bad['value'],bad['decision'])!=(base['state'],base['value'],base['decision'])
 assert detected and bad['value']=='3' and bad['decision']=='EMIT'
 put('repeticion_4.json',dict(detected=detected,id=j+1,case=k,field=f,expected=case['expected'][f],base=base,obtained=bad,anticipated=anticipated,diff=''.join(difflib.unified_diff(src.splitlines(True),alt.splitlines(True),'individual.py','mutante.py'))))

from soporte import *
import types,difflib,subprocess,ast
from fractions import Fraction as F
def literals(path):
 node=next(n for n in ast.parse(path.read_text('utf8')).body if isinstance(n,ast.Assign) and n.targets[0].id=='changes')
 return ast.literal_eval(node.value)
old=literals(R/'mutantes.py')
prior=literals(W/'uno'/'mutar6.py')
items=[
 ('colectivo',"if variable is not None and cat[variable]['naturaleza']=='proporción':return N","if False:return N",'AC-01'),
 ('ajuste',"if proof['base']!={'DIS-04':'intentos','DIS-07':'tiempo','GK-06':'tiros'}[k]:return B","if False:return B",'AC-02a'),
 ('colectivo',"if proof['scale']!=cat[o['var']]['unidad']:return B","if False:return B",'AC-03a'),
 ('colectivo','w if isinstance(w,list) else []','w or []','AC-04'),
 ('transporte',"try:available=m.utc(r['available'])\n  except (TypeError,ValueError):return B","available=m.utc(r['available'])",'AC-05'),
 ('colectivo',"try:frame_time=m.utc(frame['time'])\n except (TypeError,ValueError):return B","frame_time=m.utc(frame['time'])",'AC-06'),
 old[0],old[2],old[4],('transporte',"  if available>limit:continue","  if r['period']!=o['period']:return B\n  if available>limit:continue",'FC-01'),old[7],(*prior[6],'PT-MC20')]
ids=[f'MUT-AD{i:02}' for i in range(1,7)]+['MUT-MCC01','MUT-MCC03','MUT-MCC05','MUT-MC01','MUT-MC04','MUT-MC07']
if len(sys.argv)==1:
 before=hashes(R);rows=[]
 for i,name in enumerate(ids):
  raw=subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(W/'lanzar.py'),'faseB/inicioB.py','mutarB.py',str(i)])
  row=json.loads(raw);rows.append(row);print(name,str(row['error'])[:70])
  assert hashes(R)==before
 put('mutacionesB.json',rows)
else:
 i=int(sys.argv[1]);n,a,b,k=items[i];loadwork()
 src=(R/(n+'.py')).read_text('utf8');assert src.count(a)==1
 alt=src.replace(a,b)
 mod=types.ModuleType(n);sys.modules[n]=mod
 exec(compile(alt,n+'.py','exec'),vars(mod))
 from rutas import p,residual,co,fit
 cases,_=p.build();clean=read('A.json')
 if i<6:
  t=get('plan.json')['residuales'][k];r=residual(k,t,cases);base=clean['routes'][k]
  if i<3:
   bad=r['helper']['raw'];assert bad==[F(3,2),.5,10][i]
   if i!=1:assert r['direct']['raw']['auxiliary']['decision'][0]=='EMIT'
   base=base['helper'];assert base==t['oracle']
  else:
   bad={s:r[s] for s in ('direct','facade','cache')}
   for x in bad.values():
    assert x['exception']==('TypeError' if i==3 else 'ValueError') and any(v[1]==['direct','signal','total'][i-3] for v in x['route'])
   base=base['direct'].get('auxiliary') if i==5 else base['direct']['results'][5 if i==3 else 0]
   assert base['state']=='INVALID'
 elif i<9:
  base=clean['pc'][k]['actual']
  if i==7:bad=fit.coefficient('DIS-04',0,'sintético',p.known,3,proof=cases[k]['input']['proof'])
  else:
   o,bs,kw=p.inputs6(cases[k])
   if i==8:kw['cfg']['operation']='total'
   out=co.direct(o,bs,**kw);bad=(out['results'][0] if i==6 else out['auxiliary'])['value']
  assert base['state']=='INVALID' and bad==[4,1.5,26][i-6]
 else:
  base=clean['reg'][k]
  if i==9:
   x=p.history([4])[0]|dict(available='2026-01-02T00:00Z')
   bad=p.signal(p.o,[x|dict(revision=2,value=99,period='ET',available='2026-01-11T00:00Z',frame='incompatible'),x],['M1'])
  elif i==10:bad=co.adjust(15,['home'],'home',F(11,10))
  else:bad=co.weighted([15,None],[F(1,2)]*2)
  assert bad==['INVALID',F(33,2),15][i-9]
 print(dump(dict(id=ids[i],detector=k,base=base,error=bad,diff=''.join(difflib.unified_diff(src.splitlines(True),alt.splitlines(True),n,n+'.mut')),control='detección semántica')))

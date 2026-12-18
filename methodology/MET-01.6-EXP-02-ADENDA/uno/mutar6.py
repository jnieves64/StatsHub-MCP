from pre import *
import subprocess,difflib
changes=[
('transporte','  if m.utc(r[\'available\'])>limit','  if r["period"]!=o["period"]:return B\n  if m.utc(r[\'available\'])>limit'),
('colectivo','union=sorted(u)','union=sorted(list(x)+list(y))'),
('colectivo','return F(p)*c/b','return F(p)*c'),
('colectivo','if name in tags:return B','if False:return B'),
('ajuste','if solve(gram(w),beta) is None:return B','if solve(gram(w),beta) is None:return "AJUSTADO"'),
('colectivo','F(sum(w*x for x,d,w in good))/sum(w*d for x,d,w in good)','sum(w*F(x,d) for x,d,w in good)/mass'),
('colectivo','if any(not valid(v) for v,a in zip(values,w) if a):return I','if any(not valid(v) for v,a in zip(values,w) if a):return sum(a*v for v,a in zip(values,w) if valid(v))/sum(a for v,a in zip(values,w) if valid(v))'),
('colectivo','if not compatible or success>total:', 'success=min(success,total)\n if not compatible or success>total:')]
def execute(i):
 name,a,b=changes[i];src=(W/(name+'.py')).read_text('utf8')
 assert src.count(a)==1
 alt=src.replace(a,b)
 import types
 mod=types.ModuleType(name);sys.modules[name]=mod
 exec(compile(alt,name,'exec'),vars(mod))
 import ensayo as e
 k=get('fixtures.json')['detectors'][i]
 if i==0:
  r=e.history([4])[0]|dict(available='2026-01-02T00:00Z')
  v=e.signal(e.o,[r|dict(revision=2,value=99,period='ET',available='2026-01-11T00:00Z',frame='incompatible'),r],['M1'])
  result=v if isinstance(v,str) else [int(v['observations']['M1']['rev']),v['value']]
 else:result=e.run()[0][k]
 bad=json.loads(dump(result))
 checks=[lambda x:x=='INVALID',lambda x:x[1]==4,lambda x:int(x[2])==224,lambda x:x[0]=='33/2',lambda x:x[0]=='AJUSTADO',lambda x:x[1]=='3/4',lambda x:int(x[1])==15,lambda x:x[0]=='OBSERVED']
 assert checks[i](bad),(i,bad)
 print(dump(bad))
if len(sys.argv)>1:execute(int(sys.argv[1]))
else:
 rows=[]
 for i,(name,a,b) in enumerate(changes):
  k=get('fixtures.json')['detectors'][i]
  got=json.loads(subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(W/'inicio.py'),'mutar6.py',str(i)]).splitlines()[-1])
  rows.append(dict(id=f'MUT-MC{i+1:02}',source=name,detector=k,diff='-'+a+'\n+'+b,esperado=dump(get('expectativas.json')[k]),base=dump(get('A.json')['results'][k]),mutante=dump(got),estado='PASS'))
  table('mutaciones.csv',rows)
 print(len(rows))

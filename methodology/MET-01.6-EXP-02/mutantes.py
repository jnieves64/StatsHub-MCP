from pre import *
import subprocess,difflib,types
changes=[
('transporte',"if r['var']!=o['var']:return B","if r['var']!=o['var']:r=r|dict(var=o['var'])",'PC-MC03.4-1'),
('colectivo',"register(1,p,['P'])","register(1,p if valid(c) else I,['P','C'])",'PC-MC05.missing1'),
('ajuste','if prop and e!=1:return B','if prop and e!=1:return e*link(t,True)','PC-MC10.eta3'),
('colectivo'," if proof.get('complete') is None:return I"," if proof.get('complete') is None:proof=proof|dict(complete=True)",'PC-MC14.absent'),
('colectivo','if not member:return B',"if a['team']==b['team']:return B",'PC-MC19.1'),
('transporte',"  if m.utc(r['available'])>limit","  if r['period']!=o['period']:return B\n  if m.utc(r['available'])>limit",'FC-01'),
('colectivo','return F(p)*c/b','return F(p)*c','FC-04'),
('colectivo','if name in tags:return B','if False:return B','FC-06'),
('colectivo',' if not compatible or success>total:', ' success=min(success,total)\n if not compatible or success>total:','FC-11')]
if len(sys.argv)>1:
 i=int(sys.argv[1]);n,a,b,k=changes[i]
 src=(W/(n+'.py')).read_text('utf8')
 assert src.count(a)==1
 alt=src.replace(a,b)
 mod=types.ModuleType(n);sys.modules[n]=mod
 exec(compile(alt,n,'exec'),vars(mod))
 import probar as e
 if i<5:
  cases,ex=e.build()
  r=e.check(k,cases[k],ex[k],e.Facade())
  def projection(x):return [x['state'],x['value'],x['decision'][0]]
  base=projection(get('prueba_pc.json')[k]['actual'])
  expected=ex[k]
  mutant=projection(r['actual'])
  if i==2:
   args=('DIS-04',0,'sintético',e.known,3)
   q=cases[k]['input']['proof']
   base=__import__('json').loads(subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(W/'inicio.py'),'logit.py']))
   mutant=e.fit.coefficient(*args,proof=q)
   assert mutant==1.5 and base=='INVALID'
  else:assert r['status']=='FAIL' and mutant[:2]==[['OBSERVED',4],['INCOMPLETE',None],[],['OBSERVED',13],['OBSERVED',26]][i]
 else:
  base=get('prueba_reg.json')['cases'][k];expected=get('expectativas.json')[k]
  if i==5:
   v=e.history([4])[0]|dict(available='2026-01-02T00:00Z')
   mutant=e.signal(e.o,[v|dict(revision=2,value=99,period='ET',available='2026-01-11T00:00Z'),v],['M1'])
  elif i==6:mutant=e.forecasts()[0][2]
  elif i==7:mutant=e.adjust(15,['home'],'home',e.F(11,10))
  else:mutant=e.subset(2,3)
  assert mutant==['INVALID',224,e.F(33,2),['ZERO',0]][i-5]
 print(dump(dict(id=f'MUT-MCC{i+1:02}' if i<5 else 'MUT-MC'+['01','03','04','08'][i-5],detector=k,original=dump(base),mutado=dump(mutant),esperado=dump(expected),comparador='exacto semántico y racional',estado='PASS',diff=''.join(difflib.unified_diff(src.splitlines(True),alt.splitlines(True),n,n+'.mut')))))
else:
 assert all(r['status']=='PASS' for r in get('prueba_pc.json').values())
 rows=[]
 for i in range(len(changes)):
  r=json.loads(subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(W/'inicio.py'),'mutantes.py',str(i)]))
  rows.append(r);print(r['id'],r['mutado'])
 table('mutaciones_correctivas.csv',rows[:5]);table('mutaciones_anteriores.csv',rows[5:])

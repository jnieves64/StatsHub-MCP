from api4 import *
from api4 import _cached
f=load(X/'fixtures_PC.json')
oracle=load(X/'oraculos_PC.json')
for n,h in load(X/'sello.json').items():
 p=X/n
 if n in ('motor4.py','api4.py','ensayo.py','mutar.py'):p=X.parent/'MET-01.4'/n
 assert sha(p.read_bytes())==h
def stamp(day):return f'2026-01-{day:02d}T00:00Z'
def inputs():
 return [obs(i+1,v,stamp(d),appearance=i,meta={'starter':[active,stamp(d)]}) for i,d,v,active in zip(f['pos'],f['day'],f['values'],f['eligible'])]
def settings(**extra):
 return cfg(cut=f['cutoff'],expr=['starter',True],profile='FULL')|extra
def attempt(fn,*args,**kwargs):
 try:fn(*args,**kwargs)
 except ValueError as exc:
  if str(exc) in (BAD,INC,NA,'INCOMPATIBLE'):return str(exc)
  raise
 return OK
def build(rows,c):
 return universe(rows,[r['id'] for r in rows],c)
def material(rows,c):
 return Universe.build(rows,[r['id'] for r in rows],c).materialize(c)
def procedure(s,k):return s['perfil']['procedimientos']['ED-'+k]
def domain_run():
 groups=[{} for _ in range(4)];evidence=[]
 for k,r in prior.contracts.items():
  kind=r['naturaleza']
  for unit in r['observacion']:
   code=next(code for code,name in units.items() if name==unit)
   c=settings(unit=code,var=k,axis='MATCH',axis_unit='partido',expr=[],line=-1)
   rows=[obs(j,v,stamp(j),var=k,unit=code,meta={'minutes':[90,stamp(j)]}) for j,v in enumerate(f['domains'][kind]+[None],1)]
   s=material(rows,c);profile=s['perfil'];sets=s['sets'];ax=s['axis'];w=s['weights']
   val=procedure(s,'02.01')
   got=[[sets['S'],sets['VS'],sets['I'],[v['state'] for v in s['selected'].values()]],
     [w['estado'],w['ess'],w['mean']],[ax['estado'],ax.get('rachas')],
     [profile['estado'],profile['cobertura']['conteos'][3],val['estado'],val['valor'] if val['estado']==OK else None]]
   for i,group in enumerate(groups):group[k+'|'+unit]=got[i]
   evidence.append(dict(variable=k,dominio=kind,unidad=unit,contrato=r['dominio'],seleccion=len(sets['S']),validos=len(sets['VS']),pesos=w['estado'],eje=ax['estado'],perfil=profile['estado'],media=val['estado'],r90=procedure(s,'07.07')['estado'],serie=procedure(s,'08.01')['estado'],id=s['sample_id']))
 return groups,evidence
def cases(limit=20):
 rows=inputs();c=settings();u=build(rows,c);s=sample(u,c)
 r=material(rows,c);e=material(rows,settings(axis=ELIG));test=[]
 for v in (r,e):
  ax=v['axis']
  result=[ax['posiciones'],ax['estados'],ax['rachas']]
  if v is r:result.append(len(v['sets']['VS']))
  test.append(result)
 no=material([{k:v for k,v in row.items() if k!='appearance'} for row in rows],settings(weight=REAL,h=f['h']))
 test.append([no['axis']['estado'],procedure(no,'08.08')['estado'],procedure(no,'02.01')['valor'],no['weights']['estado']])
 test.append([procedure(r,'08.08')['estado'],r['axis']['rachas'][0],r['axis']['acf'],e['axis']['rachas'][0]])
 rec=[]
 for k in (REAL,ELIG,'DAY'):
  sc=settings(weight=k,h=f['h'])
  z=material(rows,sc)
  rec.append(z)
  test.append([z['config']['recencia']['distancias'],z['weights']['raw'],z['weights']['mean']])
 test.append([len({x[k] for x in rec}) for k in ('sample_id','config_id')]+[r['config_id']!=e['config_id']])
 factors={i:1 for i in u['data']}
 def exp(**args):return expand(u,s,4,f['extras']['ampliacion'],authorized=True,**args)
 test.append(attempt(exp,factors=[factors],factor_time=f['future']))
 test.append(attempt(exp,factors=[factors|{'1':-1}],factor_time=f['known']))
 test.append(attempt(exp,f1=Y,factors=[factors],factor_time=f['known']))
 inst=Universe.build(rows,list('12345'),c)
 configs=[dict(weight='context',factor_time=f['future'],factors=[factors]),dict(weight='role',factor_time=f['known'],factors=[factors|{'4':-1}]),dict(axis='FAKE'),dict(f1=Y),dict(weight='uniform')]
 parity=[]
 for changes in configs:
  q=c|changes
  parity.append([attempt(sample,u,q),attempt(inst.materialize,q),attempt(inst.materialize,q),evaluate(rows,list('12345'),q)['estado']])
 revised=deepcopy(rows);revised[0].update(order=2,rev='2')
 z=inst.materialize(c);z['weights']['mean']=99
 parity.extend([inst.materialize(c)['sample_id']!=material(revised,c)['sample_id'],inst.materialize(c)['weights']['mean']==3,attempt(expand,u,s,1,'',authorized=True,n=1)==BAD])
 test.append(parity)
 a=weights(f['signed'],f['weights'],kind=f['synthetic']['id'])
 test.append([a['mean'],a['ess']])
 signed=[obs(j,v,stamp(j),appearance=j) for j,v in enumerate(f['signed'],1)]
 invalid=sample(build(signed,c),settings(expr=[]))
 test.append([invalid['sets']['I'],invalid['sets']['VS'],invalid['weights']['mean']])
 test.append(weights([1,2],[1,-1])['estado'])
 test.append([weights([float(x)],[1],kind='SYN-SIGNED')['estado'] for x in f['bad']]+[weights([1],[float(x)])['estado'] for x in f['bad']])
 details=[]
 if limit>16:
  groups,details=domain_run()
  test.extend(groups)
 return test,details,[s,e,*rec]
def supplementary():
 rows=inputs();rows[-1].update(state='ABSENT',value=None)
 got=[material(rows,settings(weight=k,h=1))['ages'] for k in [REAL,ELIG]]
 assert got==oracle['extra']['invalid_anchor']
 # Exclusión firme rompe ambos límites. Ausencia y valor desconocido permiten solo el máximo posible.
 gap=axis(REAL,[0,1,2,3],['HIT','GAP','EXCLUDED','HIT'])
 mixed=axis(REAL,[0,1,2,3],['HIT',U,'EXCLUDED','HIT'])
 assert gap['rachas']==oracle['extra']['gap'] and mixed['rachas']==oracle['extra']['mixed']
 for missing in ('NULL','ABSENT',BAD):
  assert axis(REAL,[0,1,2],['HIT',missing,'HIT'])['rachas']==[1,3]
 assert attempt(sample,build(rows,settings()),settings(version='0'))==BAD
 assert attempt(sample,build(rows,settings()),settings(weight='DAY',h=1,anchor=f['future']))==BAD
 assert attempt(sample,build(rows,settings()),settings(positions=[0,1,2,2,4]))==BAD
 damaged=build(rows,settings());damaged['data']['1']['order']=99
 assert attempt(sample,damaged,settings())==BAD
 assert evaluate([obs(1,float('inf'),stamp(1))],['1'],cfg())['estado']==BAD
 assert attempt(expand,build(rows,settings()),sample(build(rows,settings()),settings()),2,'sin permiso')==BAD
 return dict(ultima_invalida=got,hueco=gap,desconocida=mixed)
if __name__=='__main__':
 actual,details,examples=cases()
 out=[]
 for i,(x,y) in enumerate(zip(actual,oracle['PC'],strict=True),1):
  passed=canon(x)==canon(y)
  if not passed:
   if isinstance(x,dict):print(i,[(k,v,y.get(k)) for k,v in x.items() if canon(v)!=canon(y.get(k))][:3])
   else:print(i,x,y)
  out.append(dict(id=f'PC-M{i:02}',estado='PASS' if passed else 'FAIL',esperado=canon(y).decode(),obtenido=canon(x).decode()))
 table(X/'PC.csv',out);table(X/'funcional.csv',details)
 check=supplementary()
 save(X/('correctivo_'+sys.argv[1]+'.json'),dict(pid=os.getpid(),sha256=hid([actual,details,examples,check]),adicional=check))
 save(X/'ejemplos.json',[{k:r[k] for k in ['axis','weights','config','config_id','sample_id']} for r in examples])
 print(len(out),len(details))
 assert all(r['estado']=='PASS' for r in out)

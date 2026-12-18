from motor4 import *
from itertools import product
from types import ModuleType
import subprocess
for n,h in load(X/'congelado.json').items():assert sha((X/n).read_bytes())==h
oracle=load(X/'oraculos.json')
fixture=load(X/'fixtures.json')['FM']
def dt(i):return f'2026-01-{i:02}T00:00Z'
def attempt(fn,*args,**kwargs):
 try:return fn(*args,**kwargs)
 except ValueError as err:return str(err)
def suite(m,write=False):
 o=m.obs
 def records(x):return [o(i,v,dt(i)) for i,v in enumerate(x,1)]
 def make(rr,frame='auto',**options):
  c=cfg(**options)
  if frame=='auto':frame=sorted({r['id'] for r in rr})
  u=m.universe(rr,frame,c)
  return m.sample(u,c)
 def ids(s,k='S'):return s['sets'][k]
 def revisions(s):return [k+v['rev'] for k,v in s['selected'].items()]
 def mean(s):return s['weights']['mean']
 def proj(w):return [w['mean'],w['ess']]
 def group(x):return [ids(x),mean(x)]
 def cov(s,j):return s['coverage'][j]['estado']
 def seg(*args):return m.axis(*args)['rachas']
 def status(s):return s['estado']
 tests=[];extra=[]
 cut='2026-01-10T12:00Z'
 rr=[o(i,v,dt(end),order=k,rev=str(k),avail=dt(av) if av else None) for i,end,k,av,v in fixture[0]]
 s=make(rr,cut=cut)
 tests.append([revisions(s),mean(s),sorted(s['reject'])])
 t=make(rr,cut=cut,asof='RETROSPECTIVE',extract=dt(13))
 u=make(rr,cut=cut,asof='UNVERIFIED')
 rc=deepcopy(rr);rc[3]['avail']=dt(13)
 tests.append([revisions(t),t['config']['asof'],revisions(make(rc,cut=cut,asof='RETROSPECTIVE',extract=dt(13))),revisions(u),u['config']['asof'],[i for i,r in u['selected'].items() if r['unverified']]])
 dup=make([rr[0],rr[0]|dict(source='otra'),rr[2]|dict(value=2)],cut=cut)
 tests.append([len(ids(dup,'D')),len(dup['selected']['A']['source']),len(ids(dup))])
 tests.append(attempt(make,[rr[0],rr[0]|dict(value=7),rr[0]|dict(order=0,rev='0')]))
 changes=[dict(period='H1+añadido'),dict(mode='ajustada'),dict(contract='2.0')]
 tests.append([[key(rr[0])!=key(rr[0]|v) for v in changes],[attempt(m.combine,s,s|dict(config=s['config']|v),[F(1,2)]*2) for v in changes]])
 tests.append([ids(make([rr[0]|dict(avail=cut),rr[2]|dict(end=cut)],cut=cut),'D'),attempt(make,[rr[0]|dict(end=dt(7)[:-1])])])
 f2=[o('P'+str(i),i,dt(i),meta={'starter':[v,dt(i)]}) for i,v in fixture[1]]
 for w in ('LAST','FIXED'):tests.append(group(make(f2,window=w,n=4,expr=['starter',True])))
 tests.append(ids(make([o(k,i,dt(i)) for k,i in zip('ABCD',[7,9,10,6])],cut=dt(10),window='CALENDAR',days=3,unit_time='DAY')))
 season=[r|dict(meta={'season':['Z',dt(9 if i==0 else 11)]}) for i,r in enumerate([rr[0],rr[2]])]
 tests.append([ids(make(season,cut=cut,window='SEASON',known=dt(1),season='Z',start=dt(5),until=dt(15))),*[ids(make(season,cut=cut,window='STRUCTURE',known=dt(2),start=dt(i))) for i in (8,11)]])
 tests.append(ids(make([f2[0]|dict(f1=N)],expr=['OR',['starter',True],['role','Z']])))
 g=[N,U,Y]
 tests.append([[m.logic(op,[a,b]) for a,b in product(g,repeat=2)] for op in ('AND','OR')]+[[m.logic('NOT',[v]) for v in g]])
 tests.append([attempt(m.logic,'AND',[NA]),m.logic('AND',[Y,NA],'neutral'),m.logic('OR',[N,NA],'neutral'),m.logic('NOT',[U])])
 r=records([1,2,3])
 for i,v in enumerate(r):v['meta']={'home':['away',dt(1)],'starter':[[True,False,None][i],dt(1)],'rival':[['A',None,'B'][i],dt(1)]}
 home=make(r,expr=['AND',['home','away'],['starter',True]])
 tests.append([*[ids(home,k) for k in 'EXQ'],all(len(t[-1])==2 for t in home['trace'].values())])
 rival=make(r,expr=['rival','A'])
 tests.append([ids(rival),ids(rival,'Q')])
 frame=list(map(str,range(1,21)))
 fm3=make([o(i,i,dt(i),state=BAD if i in [13,14] else 'OBSERVED',f1=Y if i<=14 else U if i==18 else N) for i in fixture[2]['D']],frame,window='LAST',n=10)
 sets=fm3['sets']
 tests.append([len(sets[k]) for k in 'R D E X Q V I S VS'.split()]+[all(sets[k]==list(map(str,v)) for k,v in fixture[2].items())])
 f11=make(records(fixture[10]))
 tests.append([v['valor'] for v in fm3['coverage'][:7]]+[f11['coverage'][7]['valor']])
 unknown=make(r,None);empty=make([])
 tests.append([cov(unknown,0),cov(unknown,4),unknown['coverage'][1]['valor'],cov(empty,0)])
 tests.append([attempt(make,r,[]),attempt(m.coverage,sets|{'V':['15']},10,{}),m.ratio(3,2,'x')['estado']])
 absent=make(records([0,1,None,3]),window='LAST',n=3)
 tests.append([ids(absent),ids(absent,'VS'),ids(absent,'V')])
 f4=make(records(fixture[3]));tests.append(proj(f4['weights']))
 for x,ages,h,unit in [fixture[4]+['APPEARANCE'],fixture[5]+['DAY']]:
  rw=[o(i,v,dt(20-d)) for i,(v,d) in enumerate(zip(x,ages))]
  rw=make(rw,weight=unit,h=h,anchor=dt(20))
  tests.append([rw['weights']['raw'],*proj(rw['weights'])])
 tests.append(m.rates(fixture[6])['result'])
 x,a,b=fixture[7];b=list(map(F,b))
 mixed=[]
 for alpha in (None,[F(1,2)]*2):
  w=m.weights(x,m.compose([a,b],alpha));mixed.extend([w['normalizados'],*proj(w)])
 tests.append(mixed)
 x,w=fixture[-1];tests.append([proj(m.weights(x,[i*z for i in w])) for z in (1,10)])
 tests.append([status(m.weights([1],[i])) for i in [-1,float('nan'),float('inf'),None,0]]+[m.weights([1,2],[0,1])['ess']])
 tests.append([attempt(m.decay,[v],h,k) for v,h,k in [(1,0,'DAY'),(1,-1,'DAY'),(1,1,'hour'),(None,1,'DAY')]])
 def subset(x):return make([o(i,i,dt(i)) for i in x])
 tests.append(m.compare(*map(subset,fixture[8]))['S']+[m.compare(empty,empty)['S'][-1]])
 tests.append(m.combine(subset([1,2]),subset([2,3]),[F(1,2)]*2))
 c=cfg(window='LAST',n=1);un=m.universe(r,list('123'),c)
 orig=m.sample(un,c);snap=canon(orig)
 add=m.expand(un,orig,1,'más horizonte',n=2)
 tests.append([snap==canon(orig),add['config_id']!=orig['config_id'],add['parent_id']==orig['sample_id'],attempt(m.expand,un,orig,2,'prohibido',f1=True)])
 two=m.sample(un,c|dict(n=2))
 tests.append([ids(m.expand(un,orig,3,'general'))!=ids(orig),m.expand(un,two,4,'factores',factors=[{'2':1,'3':2}])['weights']['raw'],m.expand(un,orig,5,'conservar')[0],*m.expand(un,orig,6,'marco insuficiente'),attempt(make,r,expr=['value',3])])
 seq=fixture[9];tests.append([seg('MATCH',list(range(5)),line) for line in (seq,['MISS' if v==U else v for v in seq])])
 ax=f11['axis'];tests.append([ax['medias'],ax['cobertura'],ax['validos']])
 noaxis=make(records(fixture[3]),positions=None,profile='FULL')
 pr=m.integrate(noaxis)['procedimientos']
 tests.append([status(noaxis['axis']),pr['ED-02.01']['valor'],pr['ED-08.08']['estado']])
 tests.append([status(m.axis('BAD',[0],['HIT'])),status(m.axis('MATCH',[0,0],['HIT','MISS'])),seg('MATCH',[1,3],['HIT']*2),m.axis('CALENDAR',[1,3,4],['HIT']*3)['acf']])
 tests.append([seg(k,pos,['HIT']*2)[0] for k,pos in [('APPEARANCE',[1,2]),('CALENDAR',[1,5]),('MATCH',[1,3])]])
 tests.append([make(r)['sample_id']==make(r[::-1])['sample_id'],*[make(r,**v)['config_id']!=make(r)['config_id'] for v in [dict(cut=cut),dict(expr=['starter',True]),dict(weight='APPEARANCE',h=1)]],make(r)['sample_id']!=make([r[0]|dict(rev='2',order=2)]+r[1:])['sample_id']])
 back=json.loads(canon(dup));material=back.pop('sample_id')
 tests.append([hid(back)==material,hid(back['config'])==back['config_id'],canon(back|dict(sample_id=material))==canon(dup),back['selected']['A']['source']==['otra','sintética']])
 profiles=[];summaries=[]
 for fx in [fixture[10],fixture[3]]:
  result=[]
  for mode in ['CORE','FULL','CUSTOM']:
   sm=make(records(fx),profile=mode,custom=['ED-02.01'])
   p=m.integrate(sm);profiles.append(p)
   z=p['procedimientos']['ED-02.01'];counts=p['cobertura']['conteos']
   result.append([p['profile_id'],p['estado'],z['estado'],z['valor'],z['denominador'],counts[:4],*counts[-1]])
  summaries.append(result)
 tests.append(summaries)
 if write:
  save(X/'muestras_ejemplo.json',[s,fm3,f11,orig,add]);save(X/'integracion.json',profiles)
 rr=records([1,2]);fields=['league','home','role','context','rival']
 for j,row in enumerate(rr):row['meta']={k:[int(j==i%2),dt(1)] for i,k in enumerate(fields)}
 families=[make(rr),make(rr,family=2,window='LAST',n=1)]+[make(rr,family=i+3,expr=[k,1]) for i,k in enumerate(fields)]+[make([row|dict(mode='ajustada') for row in rr],family=8,mode='ajustada')]
 extra.append([ids(t) for t in families]+[families[-1]['config']['mode']])
 gap=make([o(i,i,dt(i)) for i in [1,2,4,5]],list('12345'),window='EXPECTED',n=3)
 extra.append([gap['window'],ids(gap)])
 extra.append([ids(make([o(1,1,dt(1),meta={k:[1,dt(11)]})],cut=cut,expr=[k,1]),'Q') for k in ('starter','rival')])
 tie=[o(i,1,dt(1)) for i in (1,2)]
 extra.append([make(tie)['sample_id']==make(tie[::-1])['sample_id'],status(make(tie)['axis'])])
 rates=m.rates([(0,0),(3,60)])
 extra.append([rates['limite'],status(rates)])
 extreme=m.weights([1,2,3],[1e308,1e308,1e-308])
 extra.append([math.isfinite(extreme['mean']),1<=extreme['ess']<=3])
 extra.append([status(empty['weights']),mean(empty),empty['weights']['ess'],cov(empty,0)])
 with (X/'aplicabilidad.csv').open(encoding='utf-8-sig') as stream:
  cells=list(csv.DictReader(stream))
 extra.append([len(prior.contracts),len(set((v['variable'],v['elemento']) for v in cells)),all(bool(v['razon']) for v in cells),all(v['dominio']==prior.contracts[v['variable']]['naturaleza'] for v in cells),len({r['estado'] for r in cells})==3])
 before=hid(un)
 samples=[m.sample(un,c|dict(n=j)) for j in range(1,9)]
 extra.append([len({t['sample_id'] for t in samples}),hid(un)==before,attempt_socket()])
 return tests,extra,hid([profiles,samples,s,fm3,gap,tests,extra])
def attempt_socket():
 try:sys.audit('socket.synthetic_check')
 except RuntimeError:return True
 return False
def evaluate():
 import motor4
 return suite(motor4,len(sys.argv)==1)
def matches(x,y):
 return canon(x)==canon(y)
def report(t,arr):
 rows=[]
 for i,(x,y) in enumerate(zip(oracle[t],arr,strict=True),1):
  rows.append(dict(id=f'{t}-M{i:02}',esperado=canon(x).decode(),obtenido=canon(y).decode(),estado='PASS' if matches(x,y) else 'FAIL'))
 table(X/f'resultados_{t}.csv',rows)
 print(t,[v for v in rows if v['estado']!='PASS'])
 return all(v['estado']=='PASS' for v in rows)
if __name__=='__main__':
 tests,extra,h=evaluate()
 if len(sys.argv)>1:save(X/'proceso_B.json',dict(pid=os.getpid(),hash=h))
 else:
  save(X/'proceso_A.json',dict(pid=os.getpid(),hash=h))
  subprocess.run([sys.executable,'-I','-B','-S','-c',"import sys,runpy;sys.path.insert(0,'methodology/MET-01.4');runpy.run_module('ensayo',run_name='__main__')",'B'],check=True)
  b=load(X/'proceso_B.json')
  extra.append(h==b['hash'] and b['pid']!=os.getpid())
  assert report('PT',tests)&report('EX',extra)

from motor4 import *
import time,tracemalloc,statistics,subprocess,concurrent.futures as cf
fx=load(X/'fixtures.json')
def work(j):
 scenario=j//12
 mode=['constructor','CORE','FULL'][j//4%3]
 rep=j%4
 count,n,m=fx['escenarios'][scenario]
 out=X/('_bench' if not rep else '_tiempo')/f'{j}.json'
 if out.exists():return
 start=time.perf_counter
 if rep==0:tracemalloc.start()
 t=start();total=profiles=used=0;checks=hashlib.sha256()
 template=[]
 for i,v in enumerate(fx['datos_base'][:n]):
  d=(datetime(2026,1,1,tzinfo=timezone.utc)+timedelta(days=i)).isoformat()
  template.append(obs(i,v,d,meta={'minutes':[90,d],'role':[i%2,d]}))
 frame=[r['id'] for r in template]
 for e in range(count):
  entity=str(e)
  rows=[r|dict(entity=entity,value=(r['value']+e)%9+1) for r in template]
  c=cfg(entity=entity,window='LAST',family=2,profile=mode)
  u=universe(rows,frame,c)
  assert len(u['data'])==n
  for l in fx['ventanas'][:m]:
   s=sample(u,c|dict(n=l))
   assert len(s['sets']['VS'])==l and s['weights']['ess']==l
   checks.update(s['sample_id'].encode())
   if mode!='constructor':
    p=integrate(s)
    assert p['estado']==OK and p['profile_id']==mode and p['cobertura']['conteos'][3]==l and p['procedimientos']['ED-02.01']['valor']==s['weights']['mean']
    assert len(p['seleccion'])==(27 if mode=='CORE' else 82)
    profiles+=1
   total+=1;used+=l
 result=dict(escenario=scenario+1,modo=mode,repeticion=rep,entidades=count,universo=n,observaciones=n*count,muestras=total,apariciones=used,perfiles=profiles,sha256=checks.hexdigest())
 if rep:result['segundos']=start()-t
 else:result['pico_python_bytes']=tracemalloc.get_traced_memory()[1];tracemalloc.stop()
 save(out,result)
if len(sys.argv)>1:work(int(sys.argv[1]))
else:
 (X/'_bench').mkdir(exist_ok=True)
 def worker(j):
  subprocess.run([sys.executable,'-I','-B','-S','-X','utf8','-c',"import runpy,sys;sys.path.insert(0,'methodology/MET-01.4');runpy.run_module('medir4',run_name='__main__')",str(j)],stdout=subprocess.DEVNULL,check=True)
 (X/'_tiempo').mkdir(exist_ok=True)
 with cf.ThreadPoolExecutor(12) as pool:
  list(pool.map(worker,range(0,48,4)))
  list(pool.map(worker,[j for j in reversed(range(48)) if j%4]))
 data=[load(X/('_tiempo' if j%4 else '_bench')/f'{j}.json') for j in range(48)]
 preliminary=[load(X/'_bench'/f'{j}.json') for j in range(48) if j%4 and (X/'_bench'/f'{j}.json').exists()]
 if preliminary:table(X/'tiempo_preliminar.csv',preliminary)
 for i in range(0,48,4):assert len({v['sha256'] for v in data[i:i+4]})==1
 for i in range(0,48,12):
  assert len({(v['observaciones'],v['muestras'],v['apariciones']) for v in data[i:i+12]})==1
 for j in range(0,48,4):
  records=data[j+1:j+4]
  for r in records:r['mediana']=statistics.median(v['segundos'] for v in records)
 table(X/'benchmark_tiempo.csv',[r for r in data if r['repeticion']])
 table(X/'benchmark_memoria.csv',[r for r in data if not r['repeticion']])

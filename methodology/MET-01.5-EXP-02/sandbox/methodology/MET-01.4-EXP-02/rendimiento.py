from base4 import *
import time,statistics,subprocess,platform
if len(sys.argv)>1:
 version=sys.argv[1]
 sys.path.insert(0,str(X/('_'+version)))
 import motor4 as m
 n,size,k,reps=load(X/'fixtures_PC.json')['extras']['comparacion']
 def run(repetition):
  start=time.perf_counter()
  done=0;totals=[]
  for j in range(n):
   frame=[str(i) for i in range(size)]
   rows=[]
   for i in range(size):
    t=f'2026-01-{i+1:02}T00:00Z'
    rows.append(m.obs(i,(i+j)%7,t,entity=str(j),appearance=i,meta={'minutes':[90,t],'role':[i%2,t]}))
   c=m.cfg(entity=str(j),profile='FULL',family=2,window='LAST',weight='APPEARANCE',h=1,axis='APPEARANCE')
   u=m.universe(rows,frame,c)
   for length in range(4,k+4):
    s=m.sample(u,c|dict(n=length))
    p=m.integrate(s)
    assert p['estado']=='VALID' and len(p['seleccion'])==82 and p['cobertura']['conteos'][3]==length
    totals.append([s['sets']['VS'],s['weights']['mean'],s['weights']['ess'],p['procedimientos']['ED-02.01']['valor']])
    done+=1
  return dict(version=version,rep=repetition,entidades=n,observaciones=n*size,muestras=done,perfil='FULL',segundos=time.perf_counter()-start,hash_comparable=m.hid(totals),python=sys.version,cpu=os.environ.get('PROCESSOR_IDENTIFIER'))
 run(0)
 save(X/('_'+version)/'tiempos.json',[run(j) for j in range(1,reps+1)])
else:
 rows=[]
 for version in ('original','corregido'):
  subprocess.run([sys.executable,'-I','-B','-S','-X','utf8',str(X/'lanzar.py'),'rendimiento.py',version],check=True)
  times=load(X/('_'+version)/'tiempos.json')
  median=statistics.median(r['segundos'] for r in times)
  rows.extend(r|dict(mediana=median) for r in times)
  print(version,median)
 assert len({r['hash_comparable'] for r in rows})==1
 table(X/'rendimiento.csv',rows)

from prueba import *
from statistics import median
import random,time
def generate(n,l):
 rng=random.Random(1501)
 for i in range(n):
  rs=[]
  for j in range(l):
   z='SSSSSBBUNQ'[j%10]
   x=rng.randrange(7) if z in 'SB' else None
   t=rng.choice([15,45,60,90]) if z in 'SB' else 0 if z in 'UN' else None
   rs.append(row(j,z,x,t,rng.randint(1,3)))
  yield rs
results=[]
for n,l in [(100,20),(500,50)]:
 data=list(generate(n,l));expected=list(map(str,range(l)))
 for mode in ('base','integrado'):
  def run(rs,i):
   return estimate(rs,expected)['es'] if mode=='base' else [o['value'] for o in integrated(rs,expected,player='J'+str(i))['outputs']]
  run(data[0],0)
  times=[]
  for j in range(3):
   start=time.perf_counter()
   values=[run(rs,i) for i,rs in enumerate(data)]
   times.append(time.perf_counter()-start)
   if mode=='base':baseline=values
   assert values==baseline and len(values)==n
   results.append(dict(n=n,l=l,states=Counter(r['z'] for rs in data for r in rs),mode=mode,rep=j+1,seconds=times[-1],profiles=n,hash=m.hid(values)))
   save('rendimiento.json',results)
  print(n,mode,median(times),min(times),max(times))

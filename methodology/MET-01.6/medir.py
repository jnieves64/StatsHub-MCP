from colectivo import *
import random,time,statistics
def loadset(n,length):
 rng=random.Random(1601);origin='2025-12-01T00:00:00Z'
 for i in range(n):
  t=objective(team='A'+str(i),rival='B'+str(i),game='target'+str(i))
  inputs={}
  for side,team in zip(['P','C','b'],[t['team'],'D'+str(i),'E'+str(i)]):
   prefix=side+str(i)+'_'
   rows=history([rng.randrange(1,21) for j in range(length)],producer=team,prefix=prefix,origin=origin)
   if side=='C':
    for r in rows:r['against']=t['rival']
   inputs[side]=dict(rows=rows,frame=[prefix+str(j+1) for j in range(length)],mirror=side=='C',origin=origin)
  yield t,inputs
def measure():
 records=[]
 for n,l in [(20,10),(100,30)]:
  for j in range(4):
   hashes=[];start=time.perf_counter()
   for t,x in loadset(n,l):
    out=direct(t,x,via=True)
    assert all(r['state']=='OBSERVED' for r in out['results']) and all(s['profile']['estado']=='VALID' and s['n']==l for s in out['signals'].values())
    hashes.append(out['materialization_id'])
   elapsed=time.perf_counter()-start
   if not j:ref=uid(hashes);continue
   assert len(set(hashes))==n and uid(hashes)==ref
   records.append(dict(targets=n,per_signal=l,profiles=n*3,rep=j,seconds=elapsed,hash=ref,seed=1601))
   table('rendimiento.csv',records)
  t=[x['seconds'] for x in records[-3:]]
  print(n,min(t),statistics.median(t),max(t))
if __name__=='__main__':measure()

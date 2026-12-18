from oraculo import equal,F,math
def semantic(r):return [r[k] for k in ('model_id','state','value','decision','dependencies','n')]
def compare(k,t,r,control):
 goal=t['oracle'];target=t['target']
 d=r['direct'];h=r['helper']
 assert d==r['facade']==r['cache'] and r['calls']['cache']==[] and r['hit']
 assert len(d['results'])==6
 ms=d['results']
 if target in ['adjust','total','transfer']:x=d['auxiliary']
 else:x=ms[dict(mix=5,signal=0,coefficient=3,fit=3,P=0)[target]]
 if goal in ('INCOMPLETE','INVALID','NOT_APPLICABLE'):
  assert x['state']==goal and x['value']==None and x['decision'][0]=='ABSTAIN' and x['decision'][1],k
 else:
  assert x['decision'][0]=='EMIT' and x['state']=='OBSERVED' and equal(x['value'],float(goal) if target=='fit' else goal),k
 if target=='fit':
  assert d['detail']['method']=='fit' and r['calls']['direct']==r['calls']['facade']==['fit']
  assert d['detail']['training_result']==h and d['materialization_id']!=control['externo']['direct']['materialization_id']
  if k=='FC15':
   assert h['converged'] and h['rank']==1 and h['gradient']<=1e-8 and equal(h['means'],[2.,4.]) and equal(h['beta'][0],math.log(2))
   assert equal(control['externo']['direct']['results'][3]['value'],2.)
  else:assert h=='INVALID'
 else:
  proj=h
  if target=='mix' and isinstance(h,list):
   assert equal(h,['191/12','121/48']) and equal(d['detail']['dispersion'],'121/48')
   assert equal([v['value'] for v in ms],[16,15,'56/3',2.,15,'191/12'])
   proj=h[0]
  if target=='signal' and isinstance(h,dict):proj=h['value']
  if target=='P':
   assert equal(h['means'],['3/4','5/8'])
   proj=h['means'][1]
  if target=='total' and isinstance(h,list):proj=h[0]
  assert equal(proj,goal),(k,proj,goal)
 if k=='AC-01':assert equal(d['detail']['pairs']['means'],['3/4','5/8'])
 if k.startswith('AC-03'):assert d['configuration']['settings']['x']==8
 if k in ['AC-04','AC-05','AC-06','PT09','FC15']:
  old=control['total' if k=='AC-06' else 'externo']['direct']
  for i in {'AC-04':[0,1,2,3,4],'AC-05':[3],'AC-06':range(6),'PT09':[0,1,2,4,5],'FC15':[0,1,2,4,5]}[k]:
   assert semantic(ms[i])==semantic(old['results'][i]),(k,i)
 if k=='AC-05':
  assert d['signals']['P']=='INVALID' and equal([d['signals'][j]['value'] for j in ('C','b')],[14,12])
  assert all(ms[i]['state']=='INVALID' and ms[i]['decision'][0]=='ABSTAIN' for i in [0,1,2,4,5])
 return x

from oraculo import *
def check(plan,one,two):
 assert set(one)==set(plan['adversarios'])|set(plan['controles']) and len(one)==30
 assert len(plan['adversarios'])==23 and '03.4-0' not in plan['adversarios']
 for k,r in one.items():
  assert equal(r['principal']['raw'],(plan['complementos']|plan['adversarios'])[k]),k
  if 'api' in r:
   raw=r['api']['raw'];v=raw if type(raw)==str else raw['results'][1]
   assert v==plan['complementos'][k],k
 assert one['11.OFF-11missing']['emision']['raw'][0]=='EMIT'
 for k in ('03.4-0','03.4-1','02.4-3'):assert F(one[k]['principal']['raw'])==4
 assert set(two)==set(plan['residuales'])
 report={}
 for k,r in two.items():
  test=plan['residuales'][k];goal=test['baseline'];target=test['target']
  h=r['helper'];v=h.get('raw')
  for route in ('direct','facade','cache'):
   z=r[route]
   if goal in ('TypeError','ValueError'):
    assert z.get('exception')==goal and z['route'] and z['message'] and 'raw' not in z,(k,z.keys())
    assert h.get('exception')==goal
    assert z['memo'][0]==z['memo'][1]
    report[k]=goal+' sin salida. Sin entrada de caché'
    continue
   assert z['raw']==r['direct']['raw'] and z['raw']['materialization_id']
   if route=='cache':assert z['memo'][0]==z['memo'][1]
   out=z['raw'];models=out['results'];assert len(models)==6
   if target=='fit':
    assert 'fit' not in z['calls'] and 'coefficient' in z['calls'] and out['detail']['method']=='parámetros externos'
    assert models[3]['value']==None and models[3]['state']=='INCOMPLETE'
    if k=='FC15':
     assert v['converged'] and v['gradient']<=1e-8 and v['rank']==1 and equal(v['beta'][0],math.log(2)) and equal(v['means'],[2.,4.]) and equal(math.exp(v['beta'][0]),2.)
    else:assert v=='INVALID'
    report[k]='Sin ajuste integrado'
    continue
   if target in ('transfer','adjust','total'):x=out['auxiliary']
   else:x=models[dict(coefficient=3,signal=0,mix=5,P=0)[target]]
   if target=='P':assert equal(v['means'],['3/4','5/8']);v=v['means'][1]
   if target=='mix':
    assert equal(v,['191/12','121/48']) and equal(out['detail']['dispersion'],'121/48')
    assert equal([m['value'] for m in models],[16,15,'56/3',2.,15,'191/12'])
    v=v[0]
   if target=='total' and type(v)==list:v=v[0]
   if target=='signal' and type(v)==dict:v=v['value']
   assert equal(v,goal),(k,v,goal)
   status='INVALID' if k in ('AC-02a','AC-02b') else goal
   if status in ('INVALID','INCOMPLETE','NOT_APPLICABLE'):
    assert x['state']==status and x['value']==None and x['decision'][0]=='ABSTAIN',(k,x)
   else:assert x['state']=='OBSERVED' and equal(x['value'],goal) and x['decision'][0]=='EMIT',(k,x)
   report[k]=[v,x['state'],x['value'],x['decision']]
 return report

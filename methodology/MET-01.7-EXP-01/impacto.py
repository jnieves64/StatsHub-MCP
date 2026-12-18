from congelar import *
def controls():
 a=fixture('GK-06')
 for r in a['sample']['rows'][:2]:r['x']=.5
 yield 'GK_valido_sin_base',a,dict(history=I)
 for key in ('RETROSPECTIVE','UNVERIFIED'):
  q=fixture();q['objective']['asof']=key
  yield key,q,dict(history_decision='ABSTAIN')
 for key in ('OFF-02','DIS-02','DCP-01','DCP-02','DEF-01','DEF-07'):
  yield key,fixture(key),dict(history=F(10,3),projection=F(5,2),contribution=3)
 q=fixture();q['context']['scenarios']['items'][0]['rate']=None
 yield 'rate_missing',q,dict(scenario=I,history=F(10,3))
 q=fixture();q['sample']['rows'][0]['available']='bad'
 yield 'badtime',q,dict(history=B)
 q=fixture();q['sample']['rows'][0]['time_unit']='s'
 yield 'badunit',q,dict(history=F(10,3),rate_decision='ABSTAIN')
 q=fixture();q['context']['reference']['available']=late
 yield 'future_reference',q,dict(contribution=I,history=F(10,3))
 q=fixture();q['exposure']['constant']=False
 yield 'no_constant',q,dict(projection=I,rate=F(15,4))
 q=fixture();q['context']['scenarios']['items'][0]['z']='Q'
 yield 'unknown',q,dict(scenario=I)
if __name__=='__main__':
 put('impacto.json',{k:dict(input=q,expected=e) for k,q,e in controls()})
 put('sello_impacto.json',dict(fecha=datetime.datetime.now(datetime.timezone.utc).isoformat(),hashes={k:sha((J/k).read_bytes()) for k in ['impacto.py','impacto.json','inicial.json','inicial_log.json','intento1.txt']}))

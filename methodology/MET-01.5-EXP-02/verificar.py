from pathlib import Path
import hashlib,json,math,zipfile,sys
from fractions import Fraction as F
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def equal(x,y):
 if isinstance(y,list):return isinstance(x,list) and len(x)==len(y) and all(equal(i,j) for i,j in zip(x,y))
 if type(y)==bool:return type(x)==bool and x==y
 if type(y)==float:return math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
 if type(x)==bool:return False
 try:return F(x)==F(y)
 except (TypeError,ValueError):return x==y

def records(read):
 def get(k):return json.loads(read(k+'.json'))
 def hashed(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())
 before=get('antes')
 assert before==get('despues') and len(before['inputs'])==6
 for k,v in {**get('sello'),**get('congelado')}.items():assert sha(read(k))==v
 for k in ['consolidado','matriz','funcional','esperados','fixtures','sello']:
  assert sha(read(k+'.json'))==before['protected']['MET-01.5/'+('continuacion/' if k=='consolidado' else '')+k+'.json']
 a,b=get('procesoA'),get('procesoB')
 assert a.pop('pid')!=b.pop('pid') and a==b
 pc=get('pc')
 assert len(pc)==len(a['pc'])==len(get('inicial'))==20
 assert get('inicial')==get('base')
 results=[]
 for i,(r,x) in enumerate(zip(pc,a['pc']),1):
  assert r['id']==f'PC-EP{i:02}' and equal(x,r['expected']),(i,x)
  results.append(dict(id=r['id'],estado='PASS',actual=x,expected=r['expected']))
 cells=get('matriz');func=get('funcional');cat=get('catalogo_variables')
 assert len(cat)==64 and len(cells)==320
 grid={(r['id'],r['de']):r for r in cells}
 keys=set()
 for c in cat:
  for d in range(1,6):
   k=c['id'];de=f'DE-{d:02}';v=grid[k,de]
   assert v['version']==c['version'] and v['naturaleza']==c['naturaleza'] and v['unidad']==c['unidad'] and v['condiciones'] and v['razon'] and v['candidato']
   if d==5:assert v['clase']=='APPLICABLE'
   if d==1 and c['naturaleza']=='proporción':assert v['clase']=='NOT_APPLICABLE'
   for u in c['observacion']:
    for proof in ([True,False] if v['clase']=='CONDITIONAL' else [True]):keys.add((k,de,u,proof))
 assert len(keys)==len(func) and keys=={(v['id'],v['de'],v['unit'],v['proof']) for v in func}
 for r in func:
  value=r['x'];d=int(r['de'][-1]);status=grid[r['id'],r['de']]['clase']
  goal=value if d==5 else 'NOT_APPLICABLE' if status=='NOT_APPLICABLE' else 'INCOMPLETE' if not r['proof'] else F(value)*(90 if d==1 else 1)/r['y']
  assert r['passed'] and equal(r['actual'],r['expected']) and equal(r['actual'],goal)
 pair=[hashed(x) for x in [a,b]]
 legacy=a['legacy'];legacy['EX']+=[True,pair[0]==pair[1]]
 for group,count in [('FE',16),('PT',30),('EX',8)]:
  assert len(legacy[group])==count
  for i,(v,e) in enumerate(zip(legacy[group],get('esperados')[group],strict=True),1):
   assert equal(v,e),(group,i)
   results.append(dict(id=f'{group}{i:02}',expected=e,actual=v,estado='PASS'))
 muts=get('mutantes')
 assert [r['index'] for r in muts]==[1,5,9,13,17]
 for r in muts:
  assert r['expected']==pc[r['index']-1]['expected'] and r['detected'] and r['restored'] and not equal(r['actual'],r['expected'])
 hist=get('previas')
 assert [r['id'] for r in hist]==list(range(1,11))
 for r in hist:
  if r['status']=='REEJECUTADA':
   q=r['replay'];assert q['restored'] and not equal(q['actual'],q['expected']) and q['expected']==get('esperados')['PT'][r['pt']-1]
  else:assert r['status']=='CONSERVADA'
  assert r['detected'] and r['restored']
 old=get('consolidado')
 assert len(old)==len({(r['suite'],r['grupo'],r['caso']) for r in old})==722 and all(r['estado']=='PASS' for r in old)
 assert [sum(r['suite']==k for r in old) for k in ['2','3','3-EXP-02','4-EXP-02']]==[205,260,187,70]
 x,y=get('tiempos')
 assert x['input']==y['input'] and x['result']==y['result'] and all(len(r['seconds'])==3 and min(r['seconds'])>0 for r in (x,y))
 return dict(resultados=results,hashes=pair)
if __name__=='__main__':
 assert __debug__
 p=Path(sys.argv[1]) if len(sys.argv)>1 else D/'MET-01.5-EXP-02_evidencias_auditoria.zip'
 with zipfile.ZipFile(p) as a:
  h=json.loads(a.read('manifest.json'))
  assert sorted(a.namelist())==sorted([*h,'manifest.json']) and a.testzip() is None
  for k,v in h.items():assert sha(a.read(k))==v
  assert records(a.read)==json.loads(a.read('resultados.json'))
  ca=json.loads(a.read('criterios.json'))
  assert list(ca)==[f'CA-EC{i:02}' for i in range(1,11)] and all(v['estado']=='PASS' for v in ca.values())
  print('PASS',len(h)+1,p.stat().st_size,sha(p.read_bytes()))

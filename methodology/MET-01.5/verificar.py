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
def verify(read):
 def get(k):return json.loads(read(k+'.json'))
 for k,h in get('sello').items():assert sha(read(k))==h
 assert len(get('traza'))==106
 assert get('antes')==get('despues')
 a=get('casos_B');assert a==get('casos_C')==get('casos_A')
 mat=get('matriz');func=get('funcional')
 assert len(mat)==len({(r['id'],r['de']) for r in mat})==320
 assert {(r['id'],r['de']) for r in func}=={(r['id'],r['de']) for r in mat}
 assert all(r['passed'] and equal(r['actual'],r['expected']) for r in func)
 h=[]
 for i in 'BC':
  h.append(sha(json.dumps([get('salida_'+i),a],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()))
 assert h==get('reproduccion')['hashes'] and len(set(h))==1 and len(set(get('reproduccion')['pids']))==2
 a['EX'].extend([True,True])
 plan=get('plan')
 checks=[]
 for k,vals in get('esperados').items():
  for i,(goal,actual) in enumerate(zip(vals,a[k],strict=True),1):
   name=k+('-' if k=='FE' else '')+f'{i:02}'
   assert equal(actual,goal),(name,actual,goal)
   checks.append(dict(id=name,entrada=next(s for s in plan if name in s[:8]),esperado=goal,obtenido=actual,estado='PASS',evidencia='prueba.py, casos_B/C, funcional y reproduccion'))
 assert len(checks)==54
 ms=get('mutaciones')
 assert len(ms)==10 and all(r['restored'] and r['detected'] and r['baseline']==a['PT'][r['pt']-1] and not equal(r['mutant'],r['baseline']) for r in ms)
 r=get('reg4')
 assert len(r['results'])==70 and all(i['estado']=='PASS' and i['esperado']==i['obtenido'] for i in r['results'])
 assert r['process'][0]['hash']==r['process'][1]['hash']
 old=get('parciales')
 assert [len(v['cases']) for v in old.values()]==[197,236,137]
 assert all(r.get('resultado',r['estado'])=='PASS' for v in old.values() for r in v['cases'])
 rc=get('rendimiento')
 assert len({(r['n'],r['mode'],r['rep']) for r in rc if r['seconds']>0})==12
 for n in [100,500]:assert len({r['hash'] for r in rc if r['n']==n})==1
 return checks
if __name__=='__main__':
 assert __debug__
 p=D/'MET-01.5_evidencias_auditoria.zip'
 with zipfile.ZipFile(p) as archive:
  manifest=json.loads(archive.read('manifest.json'))
  assert sorted(archive.namelist())==sorted([*manifest,'manifest.json']) and archive.testzip() is None
  for k,v in manifest.items():assert sha(archive.read(k))==v
  assert verify(archive.read)==json.loads(archive.read('resultados.json'))
  print('Integridad verificada',len(manifest)+1,p.stat().st_size,sha(p.read_bytes()))

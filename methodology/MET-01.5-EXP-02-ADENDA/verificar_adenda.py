from pathlib import Path
import sys,json,hashlib,math,zipfile
from fractions import Fraction as F
def sha(b):return hashlib.sha256(b).hexdigest()
def hash_obj(v):return sha(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())
def equal(x,y):
 if isinstance(y,list):return type(x)==list and len(x)==len(y) and all(equal(i,j) for i,j in zip(x,y))
 if isinstance(y,dict):return isinstance(x,dict) and all(k in x and equal(x[k],v) for k,v in y.items())
 if type(y)==bool or type(x)==bool:return type(x)==type(y) and x==y
 if type(y)==float:return math.isclose(x,y,abs_tol=1e-12,rel_tol=1e-12)
 try:return F(x)==F(y)
 except (ValueError,TypeError):return x==y
def check(read):
 def get(k):return json.loads(read(k+'.json'))
 before=get('antes')
 assert before==get('despues')
 for k,h in get('sello_adenda').items():assert sha(read(k))==h
 for k in ['esperados.json','pc.json','fixtures.json','casos.py','prueba.py','contexto.py']:
  assert sha(read(k))==before['files']['MET-01.5-EXP-02/'+k]
 a,b=get('proceso1'),get('proceso2')
 assert a.pop('pid')!=b.pop('pid') and a==b
 original=get('original')['residual']
 goals=get('objetivos')
 assert len(goals)==20 and set(goals)==set(original)==set(a['residual'])
 assert equal(original['missing_unit']['es'][4],'27/122') and original['future']=='INVALID' and equal(original['U']['mean'],'10/3')
 rows=[]
 def compare(k,x,y):
  assert equal(x,y),(k,x,y)
  rows.append(dict(id=k,obtenido=x,esperado=y,estado='PASS'))
 for k,v in goals.items():
  x=a['residual'][k]
  compare(k,x,v)
  if isinstance(x,dict) and v.get('same'):
   for field in ['sample','identities']:assert x[field]==a['residual']['normal'][field]
 for i,(x,r) in enumerate(zip(a['pc'],get('pc')[:8],strict=True),1):
  assert r['id']==f'PC-EP{i:02}'
  compare(r['id'],x,r['expected'])
 for k,n in [('FE',16),('PT',30),('EX',6)]:
  assert len(a['legacy'][k])==n
  for i,(x,y) in enumerate(zip(a['legacy'][k],get('esperados')[k][:n],strict=True),1):compare(k+str(i+1).zfill(2),x,y)
 assert len(rows)==len({r['id'] for r in rows})==80
 m=get('mutacion')
 assert m['hash']==sha(read('adaptar.py')) and equal(m['expected'],a['pc'][0]) and m['actual']!=m['expected'] and m['restored']
 prev=get('conservados')
 assert len(prev)==len({i['id'] for i in prev})==749
 assert all(r['estado']=='PASS' and before['files']['MET-01.5-EXP-02/'+r['archivo']]==r['sha256'] for r in prev)
 return dict(rows=rows,hashes=[hash_obj(a),hash_obj(b)])
if __name__=='__main__':
 assert __debug__
 p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('MET-01.5-EXP-02_adenda_evidencias.zip')
 with zipfile.ZipFile(p) as z:
  h=json.loads(z.read('manifest.json'))
  assert z.testzip()==None and sorted(z.namelist())==sorted([*h,'manifest.json'])
  for k,v in h.items():assert sha(z.read(k))==v
  assert check(z.read)==json.loads(z.read('resultados.json'))
  assert json.loads(z.read('criterios.json'))=={f'AC-{i:02}':'PASS' for i in range(1,6)}
  print('PASS',len(h)+1,p.stat().st_size,sha(p.read_bytes()))

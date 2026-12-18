"""Verifica evidencia registrada, sin importar motores ni ejecutar pruebas."""
import json,hashlib,zipfile,sys
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def key(r):return (r.get('grupo',r.get('prueba')),r.get('caso',r.get('subcaso')))
def records(read):
 def get(name):return json.loads(read(name+'.json'))
 original=get('inicial/manifest')
 for k,h in original.items():assert sha(read('inicial/'+k))==h
 assert get('inicial/antes')==get('inicial/despues')==get('final')
 initial=get('inicial/parciales')
 out=[]
 for name,total,prior in zip(['2','3','3-EXP-02'],[205,260,187],[197,236,137]):
  rows=get('historicas')[name]
  old={key(r):r for r in initial[name]['cases']}
  assert len(old)==prior and len(rows)==len(set(map(key,rows)))==total and old.keys()<=set(map(key,rows))
  for r in rows:
   a,b=key(r)
   if (a,b) in old:assert old[a,b]==r
   assert r.get('resultado',r['estado'])=='PASS'
   out.append(dict(suite=name,grupo=a,caso=b,origen='repetida' if (a,b) in old else 'pendiente_completada',esperado=r['esperado'],obtenido=r['obtenido'],estado='PASS'))
  info=get('procesos')[name]
  assert len(set(info['pid']))==2 and info['hashes']==[info['referencia']]*2
 r4=get('inicial/reg4')['results']
 assert len(set(i['id'] for i in r4))==len(r4)==70
 for r in r4:
  assert r['estado']=='PASS' and r['esperado']==r['obtenido']
  out.append(dict(suite='4-EXP-02',grupo=r['id'],caso=r['id'],origen='conservada',esperado=r['esperado'],obtenido=r['obtenido'],estado='PASS'))
 assert len(out)==722
 for name,n in [('3',10),('3-EXP-02',10)]:
  x=get('integrados')[name]
  assert len(x['mutaciones'])==n and all(r['detectada'] for r in x['mutaciones'])
  assert len(x['mediciones'])==(12 if name=='3' else 24)
 return out
if __name__=='__main__':
 assert __debug__
 p=Path(sys.argv[1])
 with zipfile.ZipFile(p) as a:
  assert a.testzip() is None
  h=json.loads(a.read('manifest.json'))
  assert sorted(a.namelist())==sorted([*h,'manifest.json'])
  for k,v in h.items():assert sha(a.read(k))==v
  assert records(a.read)==json.loads(a.read('consolidado.json'))
  ca=json.loads(a.read('criterios.json'))
  assert len(ca)==16 and all(r['estado']=='PASS' for r in ca)
  print('PASS',len(h)+1,p.stat().st_size,sha(p.read_bytes()))

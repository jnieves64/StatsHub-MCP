from base4 import *
import subprocess,shutil
from pathlib import Path
changes=[
 ("positions=maps[kind]","positions=maps[ELIG] if kind==REAL else maps[kind]"),
 ("rank=maps[wt]","rank=maps[ELIG if wt==REAL else REAL]"),
 ("require(c.get('factor_time') and c['factor_time']<=limit,INC)","if c.get('action')!=4:require(c.get('factor_time') and c['factor_time']<=limit,INC)"),
 ("values=[statistic(v,kind) for v in x]","values=[num(v) for v in x]"),
 ("and value_ok(con['naturaleza'],v)","and True")]
if len(sys.argv)>1:
 i=int(sys.argv[1]);folder=X/('_MC'+str(i))
 sys.path.insert(0,str(folder))
 import pruebas_PC as t
 pt=t.oracle['MC'][i-1];expected=t.oracle['PC'][pt-1]
 # Ninguna excepción de ejecución es una detección.
 actual=t.cases(pt)[0][pt-1]
 a,b=changes[i-1]
 try:assert t.canon(expected)==t.canon(actual)
 except AssertionError:state='PASS'
 else:state='FAIL'
 save(folder/'evidencia.json',dict(id=f'MC-M{i:02}',prueba=f'PC-M{pt:02}',previo=a,cambio=b,control=t.canon(expected).decode(),obtenido=t.canon(actual).decode(),estado=state,sha256=sha((folder/'motor4.py').read_bytes())))
else:
 with (X/'PC.csv').open(encoding='utf-8-sig') as f:control=list(csv.DictReader(f))
 raw=(X/'motor4.py').read_text(encoding='utf8')
 results=[]
 for i,(a,b) in enumerate(changes,1):
  assert raw.count(a)==1
  folder=X/('_MC'+str(i));folder.mkdir(exist_ok=True)
  for n in ('api4.py','pruebas_PC.py'):shutil.copyfile(X/n,folder/n)
  (folder/'motor4.py').write_text(raw.replace(a,b),encoding='utf8')
  subprocess.run([sys.executable,'-I','-B','-S','-X','utf8',str(X/'lanzar.py'),'mutaciones_PC.py',str(i)],check=True)
  v=load(folder/'evidencia.json')
  orig=next(r for r in control if r['id']==v['prueba'])
  assert orig['estado']=='PASS' and orig['obtenido']==v['control']
  results.append(v)
  print(v['id'],v['estado'])
 table(X/'MC.csv',results)
 assert all(v['estado']=='PASS' for v in results)

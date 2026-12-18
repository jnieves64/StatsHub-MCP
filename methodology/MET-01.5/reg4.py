from pre import *
import subprocess,csv
Y=Path.cwd()/'methodology'/stages[-1]
def run(*args):
 cmd=[sys.executable,'-I','-B','-S','-X','utf8',str(Y/'lanzar.py'),*args]
 out=subprocess.check_output(cmd).decode()
 return dict(command=['python',*cmd[1:6],'lanzar.py',*args],stdout=out)
if __name__=='__main__':
 import shutil
 dest=Y/'_corregido';dest.mkdir(exist_ok=True)
 for k in ('motor4.py','api4.py','ensayo.py','oraculo.py','oraculos.json','fixtures.json','congelado.json','aplicabilidad.csv'):
  shutil.copyfile(Y/k,dest/k)
 logs=[run('regresar.py','corregido',i) for i in 'AB']+[run('pruebas_PC.py','R')]
 results=[]
 for p,n in [(dest/'resultados_PT.csv',40),(dest/'resultados_EX.csv',10),(Y/'PC.csv',20)]:
  with p.open(encoding='utf-8-sig') as stream:rows=list(csv.DictReader(stream))
  assert len(rows)==n and all(r['estado']=='PASS' for r in rows)
  results.extend(rows)
 save('reg4.json',dict(logs=logs,results=results,process=[load(dest/(i+'.json')) for i in 'AB'],pc=load(Y/'correctivo_R.json')))
 print(len(results))

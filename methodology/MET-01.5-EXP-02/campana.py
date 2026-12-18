from pathlib import Path
import sys,subprocess,os,json,hashlib,statistics
T=Path(__file__).resolve().parent
Z=T.parent/'MET-01.5'
sys.path.insert(0,str(T))
from verificar import equal
from preparar import load,sha
def write(k,x):(T/k).write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False),encoding='utf8')
def process(s,*args,source=''):
 cmd=[sys.executable,'-I','-B','-S','-X','utf8','-c',"""import os,sys,json,types
from pathlib import Path
t=Path.cwd()
os.chdir(t/'sandbox')
y=Path.cwd()/'methodology'/'MET-01.4-EXP-02'
sys.path[:0]=[str(t),str(y)]
import base4
base4.X=y
"""+s,*args]
 res=subprocess.check_output(cmd,input=source.encode(),cwd=T)
 return json.loads(res.splitlines()[-1])
def branch():
 return process("""import casos,prueba
r,g=prueba.test()
print(json.dumps(dict(pid=os.getpid(),pc=[casos.clean(casos.case(i)) for i in range(1,21)],legacy=r,output=g),default=str,allow_nan=False))""")
def mutate(k,a,b,test,index):
 p=T/k
 h=sha(p)
 source=p.read_text('utf8')
 assert source.count(a)==1
 changed=source.replace(a,b)
 result=process("""name=sys.argv[1]
sys.modules[name]=module=types.ModuleType(name)
exec(compile(sys.stdin.read(),name,'exec'),vars(module))
import casos,prueba
i=int(sys.argv[3])
v=casos.case(i) if sys.argv[2]=='PC' else prueba.test()[0]['PT'][i-1]
print(json.dumps(casos.clean(v),default=str,allow_nan=False))""",p.stem,test,str(index),source=changed)
 assert sha(p)==h
 exp=load(T/'pc.json')[index-1]['expected'] if test=='PC' else load(T/'esperados.json')['PT'][index-1]
 assert not equal(result,exp)
 return dict(source=k,old=a,new=b,expected=exp,actual=result,test=test,index=index,restored=True,detected=True)
def benchmark(old):
 return process("""import random,time
if sys.argv[1]=='old':sys.path.insert(0,str(t/'original'))
from adaptar import *
from datetime import date,timedelta
rng=random.Random(1501)
data=[]
for i in range(100):
 rs=[]
 for j in range(20):
  z='SSSSSBBUNQ'[j%10]
  x=rng.randrange(7) if z in 'SB' else None
  minutes=rng.choice([15,45,60,90]) if z in 'SB' else 0 if z in 'UN' else None
  stamp=(date(2026,1,1)+timedelta(days=j)).isoformat()+'T00:00Z'
  rs.append(row(j,z,x,minutes,rng.randint(1,3),end=stamp,available=stamp,frame_time='2025-12-01T00:00Z'))
 data.append(rs)
ids=list(map(str,range(20)))
def run():
 results=[]
 for i,rs in enumerate(data):
  s=integrated(rs,ids,player='J'+str(i))
  assert s['profile']['estado']=='VALID' and len(s['outputs'])==6
  results.append([[o['value'],o['status']] for o in s['outputs']]+[s['diagnostics'][k] for k in ('pairs','coverage','minutes','excluded_x','excluded_m','ess','structural')])
 return results
warm=run();times=[]
for j in range(3):
 start=time.perf_counter();v=run();times.append(time.perf_counter()-start)
 assert warm==v
print(json.dumps(dict(input=m.hid(data),result=m.hid(v),seconds=times)))""",'old' if old else 'new')
if __name__=='__main__':
 import shutil
 (T/'original').mkdir(exist_ok=True)
 for k in ['motor.py','adaptar.py','contexto.py']:
  shutil.copyfile(Z/k,T/'original'/k);assert sha(T/'original'/k)==sha(Z/k)
 for name in 'AB':
  r=branch();write('proceso'+name+'.json',r)
  print(name,[j for j,(x,y) in enumerate(zip(r['pc'],load(T/'pc.json')),1) if not equal(x,y['expected'])])
 mods=[('adaptar.py',' g=estimate(selected',' selected=[next(r for r in reversed(rows) if r["id"]==v["id"]) for v in selected]\n g=estimate(selected',1),
 ('motor.py','absent-set(contradictions)','absent',5),('contexto.py','if b in entered or b in left or','if',9),
 ('adaptar.py','if x>y:','if ctx.get("success") and x>y:',13),
 ('contexto.py','return F(str(x))','return F(x)',17)]
 out=[]
 for k,a,b,i in mods:
  out.append(mutate(k,a,b,'PC',i));write('mutantes.json',out)
 old=load(Z/'mutaciones.json')
 for j,r in enumerate(old,1):
  if j in (1,2,8,9):
   r.update(replay=mutate(r['source'],r['old'],r['new'],'PT',r['pt']),status='REEJECUTADA')
  else:r.update(status='CONSERVADA')
 write('previas.json',old)
 bm=[benchmark(x) for x in (True,False)]
 write('tiempos.json',bm);print(bm)

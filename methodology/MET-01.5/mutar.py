from pre import *
import subprocess,tempfile
changes=[
(1,"o['A'].append(i)","o['A'].extend([i]*len(live))"),
(4,"else 'Q'","else 'N'"),
(7,"[union,total,total-union]","[total,total,total-union]"),
(13,"if t==0:","if t==0:t=1\n if t==0:"),
(14,"F(q)*sum(x)/sum(t)","F(q)*sum(v.values())/sum(t)"),
(16,"if nested(factor)","if False"),
(20,"MATCH_END=0","MATCH_END=1"),
(22,"m.utc(r['available'])<=m.utc(cut)","True"),
(27,"div(cross,90)","div(product,90)"),
(28,"return dict(mode=","real[0]+=real[1]\n return dict(mode=")]
results=[]
for j,(pt,a,b) in enumerate(changes,1):
 k='motor.py' if j<=6 else 'contexto.py'
 before=sha(Z/k)
 if before:
  tmp=k
  src=(Z/k).read_text('utf8');assert src.count(a)==1
  changed=((src.replace(a,b).replace("w=[a[k]['w'] for k in j]","w=[a[k]['t'] if nested(factor) else a[k]['w'] for k in j]") if j==6 else src.replace(a,b)))
  if j==4:changed=changed.replace("t=[a[k]['t'] for k in j]","t=[a[k]['t'] or 1 for k in j]")
  command="""from pathlib import Path
import sys,os,json
z=Path.cwd();os.chdir(z/'sandbox')
y=Path.cwd()/'methodology'/'MET-01.4-EXP-02'
sys.path[:0]=[sys.argv[1],str(z),str(y)]
import base4
base4.X=y
import types
name=Path(sys.argv[1]).stem
sys.modules[name]=mod=types.ModuleType(name)
exec(compile(sys.stdin.read(),name,'exec'),vars(mod))
import prueba
print(json.dumps(prueba.test()[0]['PT'][int(sys.argv[2])-1],default=str))"""
  res=subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8','-c',command,tmp,str(pt)],cwd=Z,input=changed.encode())
  got=json.loads(res.splitlines()[-1])
 base=load(Z/'casos_A.json')['PT'][pt-1]
 results.append(dict(id=j,pt=pt,source=k,old=a,new=b,baseline=base,mutant=got,restored=sha(Z/k)==before,detected=base!=got))
 save('mutaciones.json',results)
 print(j,base!=got)
assert all(i['detected'] and i['restored'] for i in results)

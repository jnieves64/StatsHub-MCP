from pre import *
import subprocess
pids=[]
for tag in 'BC':
 p=subprocess.Popen([sys.executable,'-I','-B','-S','-X','utf8',str(Z/'inicio.py'),'prueba.py',tag])
 pids.append(p.pid);assert p.wait()==0
assert len(set(pids))==2
def check(tag):
 g=load(Z/('salida_'+tag+'.json'))
 v=g['outputs'][4]
 def h(x):
  return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 assert h(v['config'])==v['hc']
 for name in ['contract','period','mode','denominator']:
  assert h(v['config']|{name:'changed'})!=v['hc']
 assert g['diagnostics']['originals']['3']['x']==None and len(g['diagnostics']['pairs'])==3
 return h([g,load(Z/('casos_'+tag+'.json'))])
hashes=[check(i) for i in 'BC']
assert hashes[0]==hashes[1]
save('reproduccion.json',dict(pids=pids,hashes=hashes))
print(hashes)

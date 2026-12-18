from pathlib import Path
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from preservar import *
v=read(T/'mutantes.json')[0]
p=A/v['source']
assert v['index']==1 and sha(T/'mutantes.json')==read(A/'antes.json')['files'][T.name+'/mutantes.json']
h=sha(p)
source=p.read_text('utf8')
assert source.count(v['old'])==1
script="""from pathlib import Path
import os,sys,types,json
d=Path.cwd()
os.chdir(d/'sandbox')
y=Path.cwd()/'methodology'/'MET-01.4-EXP-02'
sys.path[:0]=[str(d),str(y)]
import base4
base4.X=y
sys.modules['adaptar']=a=types.ModuleType('adaptar')
exec(compile(sys.stdin.read(),'mutante','exec'),vars(a))
import casos
print(json.dumps(casos.clean(casos.case(1))))"""
got=json.loads(subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8','-c',script],input=source.replace(v['old'],v['new']).encode(),cwd=A).splitlines()[-1])
assert got==v['actual']!=v['expected'] and sha(p)==h
save('mutacion.json',dict(v,hash=h,actual=got))
print(got)

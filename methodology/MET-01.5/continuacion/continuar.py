from pathlib import Path
import sys,runpy,os,json,hashlib
D=Path(__file__).resolve().parent
Z=D.parent
sys.path.insert(0,str(Z))
import pre
assert pre.inventory()==pre.load(Z/'antes.json')
for n,h in pre.load(Z/'entorno.json')['documentos'].items():assert pre.sha(Path.home()/'Downloads'/n)==h
os.chdir(Z/'sandbox')
Y=Path.cwd()/'methodology'/'MET-01.4-EXP-02'
for k in ['historico.py','base4.py']:assert pre.sha(Y/k)==pre.load(Z/'antes.json')[Y.name+'/'+k]
sys.path.insert(0,str(Y))
import base4
base4.X=D
runpy.run_path(str(Y/'historico.py'),run_name='__main__')

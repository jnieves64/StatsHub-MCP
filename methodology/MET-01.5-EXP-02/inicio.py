import sys,os,runpy
from pathlib import Path
Z=Path(__file__).resolve().parent
os.chdir(Z/'sandbox')
Y=Path.cwd()/'methodology'/'MET-01.4-EXP-02'
sys.path[:0]=[str(Z),str(Y)]
import base4
base4.X=Y
sys.argv.pop(0)
runpy.run_path(str(Z/sys.argv[0]),run_name='__main__')

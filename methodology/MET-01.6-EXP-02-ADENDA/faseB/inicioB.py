import sys,runpy
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
sys.argv.pop(0)
runpy.run_path(str(root/sys.argv[0]),run_name='__main__')

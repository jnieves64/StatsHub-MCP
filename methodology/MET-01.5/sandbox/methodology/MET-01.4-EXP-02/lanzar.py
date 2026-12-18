import sys,runpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import base4
base4.X=Path(__file__).resolve().parent
if sys.argv[0].endswith('lanzar.py'):sys.argv.pop(0)
assert base4.X.name=='MET-01.4-EXP-02' and sys.flags.isolated and sys.dont_write_bytecode
runpy.run_path(str(base4.X/sys.argv[0]),run_name='__main__')
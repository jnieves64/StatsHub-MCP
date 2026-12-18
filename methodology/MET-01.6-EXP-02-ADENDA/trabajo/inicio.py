import sys,runpy,os
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
os.environ['PYTHONDONTWRITEBYTECODE']='1'
assert sys.flags.isolated and sys.dont_write_bytecode and __debug__
sys.argv.pop(0)
runpy.run_path(str(root/sys.argv[0]),run_name='__main__')

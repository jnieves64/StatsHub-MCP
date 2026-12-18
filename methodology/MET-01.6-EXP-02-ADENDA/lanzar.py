import sys,runpy
from pathlib import Path
assert sys.flags.isolated and sys.dont_write_bytecode and __debug__
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
sys.argv.pop(0)
runpy.run_path(str(base/sys.argv[0]),run_name='__main__')

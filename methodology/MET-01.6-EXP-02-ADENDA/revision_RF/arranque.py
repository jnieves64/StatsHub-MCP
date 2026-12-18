from pathlib import Path
import runpy,sys
base=Path(__file__).resolve().parent
sys.path[:0]=[str(base),str(base.parent/'faseB')]
sys.argv.pop(0)
runpy.run_path(str(base/sys.argv[0]),run_name='__main__')

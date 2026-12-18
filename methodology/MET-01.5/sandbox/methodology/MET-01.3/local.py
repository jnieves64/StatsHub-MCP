import sys,os,runpy
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
sys.path.insert(0,str(root))
def audit(e,args):
    if e.startswith(('socket.','os.system','os.startfile')): raise PermissionError(e)
sys.addaudithook(audit)
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')


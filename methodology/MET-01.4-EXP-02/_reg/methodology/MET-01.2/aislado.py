import sys,os,runpy
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
assert Path(sys.prefix).resolve()==root/'.venv' and sys.prefix!=sys.base_prefix and sys.flags.isolated
def restringir(evento,args):
    if evento.startswith(('socket.','subprocess.','os.system','os.startfile')):
        raise PermissionError(evento)
sys.addaudithook(restringir)
sys.path.insert(0,str(root))
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')


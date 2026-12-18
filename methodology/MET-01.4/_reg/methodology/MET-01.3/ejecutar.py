"""Repetición en subdirectorio nuevo del experimento, preservando las evidencias."""
from base import *
import subprocess,shutil,uuid
def run(*args):
    subprocess.run([sys.executable,'-I','-B','local.py',*args],cwd=folder,check=True)
if __name__=='__main__':
    assert inventory()==read('antes.json')
    folder=ROOT/('repeticion_'+uuid.uuid4().hex)
    folder.mkdir()
    for p in [*ROOT.glob('*.py'),*ROOT.glob('*.md'),*map(Path,['fixtures.json','inventario.json','inventario_autorizado.json'])]:
        shutil.copyfile(p,folder/p.name)
    run('oraculo.py')
    for name in 'AB': run('bateria.py',name)
    run('regresion.py')
    run('rendimiento.py')
    assert all((folder/(name+'.json')).read_bytes()==(ROOT/'A.json').read_bytes() for name in 'AB')
    assert read(folder/'regresion.json')['conforme']
    assert inventory()==read('antes.json')
    print(folder)


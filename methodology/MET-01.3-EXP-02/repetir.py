from util import *
from verificar import measurements,check
import uuid,subprocess,shutil
check()
folder=root/('repeticion_'+uuid.uuid4().hex)
folder.mkdir()
for name in load('manifest.json'):
    if Path(name).suffix=='.py' or name in ('plan_congelado.json','fixtures.json','variables.json','principios_originales.csv','criterios_aceptacion.md','protocolo.md'):
        shutil.copyfile(root/name,folder/name)
def run(*args):
    subprocess.run([sys.executable,'-I','-B','local.py',*args],cwd=folder,check=True)
run('oraculo.py')
for branch in 'AB':
    run('pruebas.py',branch)
    assert (folder/(branch+'.json')).read_bytes()==(root/'A.json').read_bytes()
run('regresar.py')
assert load(folder/'resultados_regresion.json')['exp01']
run('medir.py')
measurements(folder/'resultados_rendimiento.csv')
assert [r['sha256'] for r in readcsv(folder/'resultados_rendimiento.csv')]==[r['sha256'] for r in readcsv('resultados_rendimiento.csv')]
check()
print(folder)


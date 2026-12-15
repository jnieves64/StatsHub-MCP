from util import *
import subprocess,shutil,uuid
def regression():
    tmp=root/('aislada_'+uuid.uuid4().hex)
    tmp.mkdir()
    exp=tmp/'MET-01.3'
    exp.mkdir()
    second=tmp/'MET-01.2'
    second.mkdir()
    copied={}
    try:
        for src,dst,names in [(old,exp,'local.py base.py plan.py adenda.py congelar.py oraculo.py bateria.py rendimiento.py regresion.py estadistica.py entrada.py diagnostico.py fixtures.json criterios_aceptacion.md protocolo.md inventario.json inventario_autorizado.json'),(prior,second,'registro.py motor.py fixtures.py pruebas.py nombres.txt catalogo_variables.json resultados.json')]:
            man=load(src/'manifest.json')
            for name in names.split():
                p=dst/name
                shutil.copyfile(src/name,p)
                assert sha(p.read_bytes())==man[name]
                copied[str(p.relative_to(tmp))]=man[name]
        shutil.copyfile(prior/'manifest.json',second/'manifest.json')
        def run(*args):subprocess.run([sys.executable,'-I','-B','local.py',*args],check=True,cwd=exp)
        run('oraculo.py')
        for branch in 'AB':run('bateria.py',branch)
        run('regresion.py')
        run('rendimiento.py')
        a=load(exp/'A.json')
        h=[sha((exp/(k+'.json')).read_bytes()) for k in 'AB']
        meta=[load(exp/(k+'_meta.json')) for k in 'AB']
        reg=load(exp/'regresion.json')
        rc=readcsv(exp/'resultados_rendimiento.csv')
        extra=[h[0]==h[1] and meta[0]['pid']!=meta[1]['pid']]+[v['detectada'] for v in a['mutaciones']]+[reg['conforme']]+[int(v['completados']) for v in rc]
        original=load(old/'resultados.json')['casos']
        actual=a['casos']+[row|dict(obtenido=v,estado='PASS' if v==row['esperado'] else 'FAIL') for row,v in zip(original[236:],extra)]
        ok=len(actual)==260 and actual==original and h==['9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87']*2
        save('resultados_regresion.json',dict(copias=copied,hashes=h,procesos=meta,casos=actual,mutaciones=a['mutaciones'],rendimiento=rc,exp01=ok,met012=reg))
        print(ok,reg['conforme'])
    finally:
        assert tmp.resolve().parent==root and tmp.name.startswith('aislada_')
        shutil.rmtree(tmp)
if __name__=='__main__':regression()


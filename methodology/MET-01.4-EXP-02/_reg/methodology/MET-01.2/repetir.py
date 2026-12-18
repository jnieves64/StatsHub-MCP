import subprocess, sys, os, csv, hashlib
from pathlib import Path

root=Path(__file__).resolve().parent
os.chdir(root)
assert Path(sys.prefix).resolve()==root/'.venv' and sys.prefix!=sys.base_prefix and sys.flags.isolated
repo=root.parent.parent

def inventario():
    filas={}
    for directorio,dirs,archivos in os.walk(repo,onerror=fallar):
        if Path(directorio)==root:
            dirs.clear()
            continue
        for nombre in archivos:
            p=Path(directorio)/nombre
            with p.open('rb') as f:
                filas[str(p.relative_to(repo))]=hashlib.file_digest(f,'sha256').hexdigest().upper()
    return filas

def fallar(e):
    raise e

def ejecutar(*args):
    subprocess.run([sys.executable,'-I','-B','aislado.py',*args],check=True)

if __name__=='__main__':
    with open('antes.csv',encoding='utf-8-sig') as f:
        original={r['ruta']:r['sha256'] for r in csv.DictReader(f)}
    if inventario()!=original:
        raise SystemExit('BLOCKED: el inventario previo difiere de antes.csv. Se conserva la línea base.')
    for replica in 'AB':
        Path(replica).mkdir(exist_ok=True)
        ejecutar('pruebas.py',replica)
    with open('despues.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,quoting=csv.QUOTE_ALL)
        w.writerow(['ruta','sha256'])
        w.writerows(sorted(inventario().items()))
    ejecutar('informe.py')
    ejecutar('verificar.py')


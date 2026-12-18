from base4 import *
import subprocess,shutil,concurrent.futures as cf
deps()
m=X/'_reg'/'methodology'
c=m/C.name
if not c.exists():
 for d in (A,B,C):
  y=m/d.name;y.mkdir(parents=True)
  for n in load(d/'manifest.json'):
   if n.endswith('.py') or n in ('principios_descriptivos.csv nombres.txt variables.json principios_originales.csv plan_congelado.json fixtures.json protocolo.md criterios_aceptacion.md inventario.json inventario_autorizado.json catalogo_variables.json resultados.json hallazgos.csv'.split()) and not (d==C and n=='resultados.json'):
    shutil.copyfile(d/n,y/n)
  if d!=C:shutil.copyfile(d/'manifest.json',y/'manifest.json')
if not (m/B.name/'principios_descriptivos.csv').exists():
 shutil.copyfile(B/'principios_descriptivos.csv',m/B.name/'principios_descriptivos.csv')
 for f in ['antes','despues']:(c/(f+'.json')).rename(c/(f+'_inicial.json'))
def run(*args):
 subprocess.run([sys.executable,'-I','-B','local.py',*args],check=True,cwd=c)
if not (c/'antes.json').exists():
 run('util.py','antes')
 if not (c/'auditoria_algebraica.json').exists():run('oraculo.py')
 for k in 'AB':run('pruebas.py',k)
def measurement(i):
 p=c/f'rc{i}.json'
 if not p.exists():
  code="""import sys;sys.path.insert(0,'.');import medir as t;i=int(sys.argv[1]);n,m=t.load('fixtures.json')['scenarios'][i//6];t.save('rc%d.json'%i,t.measure(i//6+1,['CORE','FULL'][i%6//3],i%3+1,n,m))"""
  subprocess.run([sys.executable,'-I','-B','-c',code,str(i)],cwd=c,check=True)
 return load(p)
with cf.ThreadPoolExecutor(7) as pool:
 task=None if (c/'resultados_regresion.json').exists() else pool.submit(run,'regresar.py')
 rc=list(pool.map(measurement,range(24)))
 if task:task.result()
table(c/'resultados_rendimiento.csv',rc)
assert [r['sha256'] for r in rc]==[r['sha256'] for r in csv.DictReader((C/'resultados_rendimiento.csv').open(encoding='utf-8-sig'))]
save(c/'revision.json',{p.name:sha(p.read_bytes()) for p in c.glob('*.py')})
assert not (m/B.name/'tmpva8h63pl').exists()
save(c/'carpeta_restringida.json',dict(antes=load(c/'antes.json')['comprobacion_separada'],despues=[]))
if not (c/'despues.json').exists():run('util.py','despues')
run('cerrar.py')
z=load(c/'resultados_regresion.json'); out=[]
for d,g,hs in [(A,z['met012']['subcasos'],z['met012']['hashes']),(B,z['casos'],z['hashes']),(C,load(c/'resultados.json')['casos'],[sha((c/(k+'.json')).read_bytes()) for k in 'AB'])]:
 orig=load(d/'resultados.json')
 assert hs==orig.get('hashes',orig.get('sha256')) and g==orig.get('casos',orig.get('subcasos')),d
 for row in g:
  out.append(dict(suite=d.name,grupo=row.get('grupo',row.get('prueba')),caso=row.get('caso',row.get('subcaso')),estado=row['resultado'] if d==A else row['estado'],esperado=json.dumps(row['esperado'],ensure_ascii=False),obtenido=json.dumps(row['obtenido'],ensure_ascii=False),hash=hs[0]))
table(X/'regresiones.csv',out)
print(len(out))
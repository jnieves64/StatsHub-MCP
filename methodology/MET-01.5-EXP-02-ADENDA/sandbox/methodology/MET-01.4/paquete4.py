from base4 import *
from verificar4 import verify,package,read
import zipfile
verify()
assert all(t['estado']=='PASS' for t in read('criterios_CA.csv'))
name='MET-01.4_evidencias_auditoria.zip'
files={p.name:p.read_bytes() for p in X.iterdir() if p.is_file() and p.name not in (name,'manifest.json')}
required='informe.md entorno.json entradas_hash.json inventario_MP.csv principios_PS.csv aplicabilidad.csv fixtures.json oraculos.json resultados_PT.csv resultados_EX.csv resultados_MUT.csv regresiones.csv criterios_CA.csv trazabilidad.csv hallazgos.csv benchmark_tiempo.csv benchmark_memoria.csv muestras_ejemplo.json integracion.json antes.json despues.json'.split()
assert set(required)<=files.keys()
for n,b in files.items():
 s=b.decode('utf-8-sig')
 assert Path.home().name.lower() not in s.lower() and not re.search(r'(?i)[a-z]:[\\/]+users[\\/]|-{5}BEGIN .*PRIVATE KEY-{5}|[\w.+-]+@[\w.-]+\.[a-z]{2,}|https?://[^/\s]+:[^/\s]+@',s),n
save(X/'manifest.json',{n:dict(bytes=len(v),sha256=sha(v)) for n,v in files.items()})
files['manifest.json']=(X/'manifest.json').read_bytes()
with zipfile.ZipFile(X/name,'x',zipfile.ZIP_DEFLATED) as z:
 for n,b in sorted(files.items()):z.writestr(n,b)
package()
print(X/name,len(files),(X/name).stat().st_size,sha((X/name).read_bytes()))
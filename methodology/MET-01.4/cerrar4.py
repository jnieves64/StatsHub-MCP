from base4 import *
from matriz import proto
from verificar4 import verify,read,package
from collections import Counter
import zipfile,statistics
assert deps()==load(X/'entradas_hash.json')['dependencias']
save(X/'despues.json',inventory())
assert load(X/'antes.json')==load(X/'despues.json')
verify()
osver=sys.getwindowsversion()
save(X/'entorno.json',dict(os='Windows',build=osver.build,python=sys.version,procesador=os.environ.get('PROCESSOR_IDENTIFIER'),logicos=os.cpu_count(),semilla=1401,trabajadores_maximos=12,dependencias='stdlib + módulos locales verificados MET-01.3 EXP02',tolerancias=dict(rel=1e-12,abs=1e-12)))
tests=read('resultados_PT.csv')+read('resultados_EX.csv')
cases={r['id']:r['estado'] for r in tests}
def ok(scope):
 return all(cases[('EX' if i<0 else 'PT')+'-M%02d'%abs(i)]=='PASS' for i in scope)
pt=[[1,2,3,4,5,6],[1,6,-3],[11,31],[12,13,14,15],[7,8,9,10,-2],[16,17,18,19,-2],[20],[21,22,23],[24,-5],[25,26,27,28,-6],[29,30],[31,32],[35],[33,36,37],[34,-2],[38,39,-9,-10],[40]]
checks=[('entradas_hash.json',len(docs)==2),('trazabilidad.csv',len(read('trazabilidad.csv'))==87),('aplicabilidad.csv EX-M08',ok([-8]))]
checks.extend((' '.join(('EX' if j<0 else 'PT')+'-M%02d'%abs(j) for j in keys),ok(keys)) for keys in pt)
checks+=[('resultados_PT.csv y resultados_EX.csv',len(tests)==50 and all(r['estado']=='PASS' for r in tests)),('resultados_MUT.csv y regresiones.csv',all(r['estado']=='PASS' for r in read('regresiones.csv')+read('resultados_MUT.csv'))),('benchmark_tiempo.csv y benchmark_memoria.csv',len(read('benchmark_tiempo.csv'))+len(read('benchmark_memoria.csv'))==48),('antes.json, despues.json, manifest.json, verificar4.py',load(X/'antes.json')==load(X/'despues.json'))]
criteria=[dict(id=k,criterio=txt,estado='PASS' if passed else 'FAIL',evidencia=ev) for (k,txt),(ev,passed) in zip(re.findall(r'^- (CA-M\d+): (.+)$',proto,re.M),checks,strict=True)]
assert len(criteria)==24
table(X/'criterios_CA.csv',criteria)
findings=[
 ('HA-19','Mitigación sintética','PT35 y suplemento','Eje omitido o índice ausente afecta al cálculo temporal. Se mantiene media independiente.'),
 ('HA-20','Mitigación sintética','PT33/36/37 y suplemento','Continuidad por eje. El hueco interrumpe racha confirmada y permite solo un límite superior. ACF convencional requiere regularidad.'),
 ('HA-21','Mitigación sintética','PT34 EX02 PT40 y suplemento','Separación del marco esperado y registros recibidos. En FM11 hay cinco participaciones y cuatro valores válidos.'),
 ('HA-07/08/09','Mitigaciones locales','EX08 y suplemento','Registro previo, dominios e identidad explícitos. No se alteraron las investigaciones anteriores.'),
 ('HA-10/18','Diferidos','EX05 y norma B11','Sin nueva política de exposición cero ni resolución de HA18.'),
 ('INC-01','Corregida','historico.py','La copia inicial omitía principios_descriptivos.csv. Se incorporó desde el origen verificado y se repitieron inventarios y comprobaciones afectadas. El exportador distingue estado semántico de resultado de prueba.'),
 ('INC-02','Corregida','ensayo.py','FM08 conserva racionales codificados en JSON. El lector del fixture reconstruye Fraction antes de componer.'),
 ('INC-03','Corregida','motor4.expand','Se normalizó el contexto temporal al reutilizar la configuración en expansión. El primer intento mezcló Z y +00:00.'),
 ('INC-04','Detección reforzada','inicial_resultados_MUT.csv.txt','MUT01 sobrevivió inicialmente por el segundo corte de la ventana ALL. PT06 comprueba ahora admisión en D con los mismos IDs congelados.'),
 ('INC-06','Corregida','cerrar4.py','El informe buscaba el hash de proceso en la raíz. Se corrigió la ruta de lectura y se revalidó el cierre.'),
 ('INC-05','Corregida','medir_inicial.txt','El primer resumen comparaba hashes entre perfiles distintos. Se exige identidad por modo y misma carga entre modos. Tiempos preliminares descartados por concurrencia con memoria.')]
table(X/'hallazgos.csv',[dict(id=k,estado=t,evidencia=e,detalle=d) for k,t,e,d in findings])
def md(rows):return '\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows)
t=read('benchmark_tiempo.csv');mem=read('benchmark_memoria.csv')
perf=[[r['escenario'],r['modo'],r['observaciones'],r['muestras'],r['perfiles'],round(float(t[i*3]['mediana']),4),r['pico_python_bytes']] for i,r in enumerate(mem)]
reg=read('regresiones.csv')
inv=load(X/'antes.json')
env=load(X/'entorno.json')
outcome='PASS' if all(v['estado']=='PASS' for v in criteria) else 'FAIL'
report=f"""# MET-01.4-C · EXP-01 v1.0.0
## Dictamen experimental {outcome}
40 pruebas, 10 controles, 15 mutaciones detectadas en la serie final y 652 regresiones conformes. Se verificaron 67 elementos, 20 principios, 64 contratos, 4288 relaciones y 48 mediciones. Alcance sintético. Se recomienda auditoría independiente. Sin cierre definitivo ni declaración N3.

## Método y ejecución
Se utilizaron los dos textos reconstruidos v1.0.0 autorizados por el usuario, con tamaños y huellas verificadas en base4.py. Los originales históricos perdidos no se presuponen recuperados. Windows {env['build']}, {env['python']}, {env['procesador']}, {env['logicos']} procesadores lógicos. Python aislado con biblioteca estándar y componentes locales. Sin consultas externas, autenticaciones, instalaciones ni uso de IA en ejecución. Se bloquearon las operaciones de socket del motor mediante gancho de auditoría. La declaración de aislamiento se basa en código y ejecución local, sin captura independiente de tráfico.

B01–03 construyen un universo por entidad, unidad, variable, periodo, modalidad y versión. Las tablas de conjuntos usan encuentro como clave abreviada dentro de ese contexto. Las revisiones conservan sus fuentes. AS_KNOWN aplica doble tiempo. En FM01 se ensaya C sin acreditar y con acreditación explícita a la extracción. B04–05 separan F1 del árbol opcional y distinguen últimas elegibles, ventana fija de D y ventana esperada R. La lista R es cronológica, identificada y conocida al corte. El marco desconocido produce razones incompletas. B06 conserva ocho denominadores. B07–08 usan racionales, normalización exacta y Decimal de 50 cifras para exponentes fraccionarios. Exponentes fuera de rango se limitan explícitamente. B09–10 comparan S y VS, bloquean revisiones incompatibles y conservan parentesco. B11 representa huecos sin imputar y separa calendario, encuentros y apariciones. B12 usa JSON canónico, SHA-256, configuración, instantánea y adaptador de perfiles. api4.Universe añade instantáneas inmutables y caché por contenido y configuración. Las ampliaciones precisan una razón y autorización del invocante.

El adaptador usa el catálogo entregado por MET-01.2 y la implementación de perfiles MET-01.3 EXP02. El perfil mantiene su semántica histórica. En FM11 ABSENT permanece en D, pero el perfil legado cuenta cuatro estadísticas disponibles. Se conservan las revisiones individuales en la muestra y una identidad de lote en el adaptador. Las seis salidas están en integracion.json. Las posiciones se interpretan en UTC. Los parámetros de ejemplos y ventanas son sintéticos. El límite de la racha posible no acredita continuidad.

## Trazabilidad y exactitud
Semilla 1401. oraculo.py no importa el motor. Las referencias racionales se conservan en texto exacto, junto con los IDs y estados. Tolerancia 1e-12 absoluta y relativa para contraste irracional. Los hashes del inventario congelado están en congelado.json. El hash de resultados de los dos procesos fue {load(X/'proceso_A.json')['hash']}. Las matrices PT y EX guardan esperado y obtenido. El suplemento incluye 15 contrastes adicionales y 172 combinaciones variable-unidad de dominio y cobertura básica. Como contraste suplementario, se enumeraron 125 combinaciones de tres posiciones con cinco estados, cada una bajo tres ventanas. Las 375 comparaciones de conjuntos, IC07 y perfil fueron conformes. Las celdas de aplicabilidad son relaciones conceptuales, no 4288 ejecuciones aritméticas. Distribución {dict(Counter(v['estado'] for v in read('aplicabilidad.csv')))}.

| Suite | Casos | SHA-256 matemático |
|---|---:|---|
{md([[d,sum(r['suite']==d for r in reg),next(r['hash'] for r in reg if r['suite']==d)] for d in sorted(set(v['suite'] for v in reg))])}

Se ejecutaron las suites en copias aisladas con archivos de entrada contrastados por manifiesto. EXP02 reejecutó las dos ramas, la regresión anidada, las 24 mediciones históricas con sus semillas mediante la función original measure y el cierre original. Los subcasos se compararon íntegros con los registros previos. El oráculo histórico de EXP01 conserva sus dos discrepancias iniciales de FD01 y las correcciones autorizadas ya presentes en esa suite.

## Criterios
| Criterio | Resultado | Evidencia |
|---|---|---|
{md([[r['id'],r['estado'],r['evidencia']] for r in criteria])}

## Rendimiento
| Escenario | Modo | Observaciones únicas | Muestras | Perfiles | Mediana s | Pico Python bytes |
|---|---|---:|---:|---:|---:|---:|
{md(perf)}

Cada fila resume tres ejecuciones temporales y una de memoria separada. Se procesaron {sum(int(v['muestras']) for v in t+mem)} muestras y {sum(int(v['perfiles']) for v in t+mem)} perfiles en la serie aceptada. Las ventanas LAST sobre un universo compartido tienen tamaños consecutivos desde 3 hasta 6, 8, 10 o 12. El generador usa los 200 valores congelados y un desplazamiento determinista por entidad. Las observaciones únicas son por corrida. Los hashes concatenan los identificadores de las muestras y se comparan dentro de cada configuración. Se verifica el perfil mediante modo, selección, n y media. Las mediciones usan el constructor y adaptador directos, sin la caché adicional de api4, sin escritura masiva de perfiles. Se limitaron los trabajadores concurrentes a 12. La ejecución instrumentada comenzó antes de corregir la normalización UTC de expand, función que no interviene en el benchmark. Los caminos medidos permanecieron iguales en las series aceptadas. La carga del equipo afecta la latencia. Los picos corresponden a tracemalloc por proceso, no a RAM total. No se acredita SLA ni extrapolación a datos reales.

## Hallazgos y límites
{chr(10).join('- '+k+' — '+d for k,_,_,d in findings)}

La validación cubre los casos ensayados y no demuestra ausencia de otros fallos. Las entradas requieren el esquema indicado, ejes y metadatos externos conocidos, sin inferir facultades comerciales ni continuidad no documentada. La cobertura de temporalidad para grupos sin eje suficiente se marca incompleta. El tamaño efectivo no establece independencia ni suficiencia estadística. Sin modelos predictivos, estimaciones de valor esperado ni recomendaciones deportivas.

## Preservación y reproducción
Se compararon {len(inv['archivos'])} archivos mediante SHA-256. Las {len(inv['exclusiones'])} exclusiones incluyen metadatos técnicos de control de versiones, entorno virtual, temporal restringido y potenciales credenciales o cachés de transporte. No se atribuye igualdad binaria a las exclusiones. Las rutas sensibles de exclusión están identificadas por hash. Los directorios de ejecución aislada y los archivos de trabajo intermedios quedan fuera del ZIP. Véanse reproducir.md, entradas_hash.json y manifest.json. El verificador autónomo comprueba matrices y paquete.
"""
(X/'informe.md').write_text(report,encoding='utf8')
print(outcome,perf)

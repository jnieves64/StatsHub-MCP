from pruebas import *
from documentar import document,test_groups
from collections import Counter
import platform
def hashfile(p):return sha(Path(p).read_bytes())
def status(states):
    return next((k for k in ['FAIL','BLOCKED','NOT_RUN','PASS'] if k in states),'NOT_RUN')
def join(values):return chr(10).join(values)
def report():
    catalog=document()
    result=load('A.json')
    checks=result['casos'].copy()
    def check(i,*vals):
        assert len(vals)==len(expect[i])
        checks.extend(case(i,k,y) for k,y in zip(expect[i],vals))
    pre,post=load('antes.json'),load('despues.json')
    guard=load('carpeta_restringida.json')
    intact=pre==post and guard['antes']==guard['despues']==[]
    hashes=[hashfile(k+'.json') for k in 'AB']
    pids=[load(k+'_meta.json')['pid'] for k in 'AB']
    check(60,pids[0]!=pids[1],hashes[0]==hashes[1])
    reg=load('resultados_regresion.json')
    priorreg=reg['met012']
    same=hashfile('nucleo.py')==hashfile(old/'estadistica.py') and hashfile('variables.json')==hashfile(prior/'catalogo_variables.json') and hashfile('principios_originales.csv')==hashfile(old/'principios_descriptivos.csv')
    check(-13,sum(v['estado']=='PASS' for v in reg['casos']),reg['hashes'][0],sum(v['detectada'] for v in reg['mutaciones']),reg['exp01'],same)
    check(-14,sum(v['resultado']=='PASS' for v in priorreg['subcasos']),priorreg['hashes'][0],priorreg['conforme'])
    rc=readcsv('resultados_rendimiento.csv')
    assert [r['id'] for r in rc]==list(expect[-15])[:24]
    check(-15,*[int(r['completados']) for r in rc],sum(int(r['observaciones']) for r in rc),sum(int(r['completados']) for r in rc),
        all(int(r['ejecutados'])==(82 if r['perfil']=='FULL' else len(cat.core)) and int(r['ejecutados'])+int(r['omitidos'])==82 for r in rc) and not target(p,20))
    check(-16,intact,load('revision.json')=={path.name:hashfile(path) for path in root.glob('*.py')},pids[0]!=pids[1] and same)
    mapping={(v['grupo'],v['caso']):v for v in checks}
    planned=load('plan_congelado.json')['casos']
    assert len(mapping)==len(checks)==len(planned)
    checks=[mapping[g,k] for g,k,_ in planned]
    assert canon([[r['grupo'],r['caso'],r['esperado']] for r in checks])==canon(planned)
    table('matriz_pruebas.csv',checks)
    groups={}
    for i in expect:
        states=[v['estado'] for v in checks if v['grupo']==group(i)]
        groups[group(i)]=dict(esperados=len(expect[i]),ejecutados=sum(x in ('PASS','FAIL') for x in states),aprobados=states.count('PASS'),estado=status(states))
    def passed(*keys):return all(groups[group(k)]['estado']=='PASS' for k in keys)
    findings=readcsv('hallazgos.csv')
    table('matriz_resolucion_hallazgos.csv',[v|dict(contraste_local=status([groups[k]['estado'] for k in v['pruebas'].split()])) for v in findings])
    ev=['PT-D31 y D32','Catálogo y PT-D48','PT-D31 a D60','EX-D09 a D16','EX-D09','PT-D44','PT-D45 y D46','PT-D47 a D49','PT-D50 y EX-D10','PT-D51 a D54','PT-D55 y D56','EX-D12','EX-D13 mutantes','EX-D13','EX-D14','EX-D15','PT-D60','EX-D16 inventarios','Inspección local y revisión de código','Manifiesto, matrices y verificación separada']
    conditions=[passed(31,32),all(r['estado'] in ('DIRECT','GROUPED','DERIVED') for r in catalog) and passed(48),passed(*range(31,61)),passed(*range(-16,-8)),passed(-9),passed(44),passed(45,46,-11),passed(47,48,49,57,58,59),passed(50,-10),passed(51,52,53,54),passed(55,56),passed(-12),sum(x['detectada'] for x in reg['mutaciones'])==10,passed(-13),passed(-14),passed(-15),passed(60),intact,passed(-16),all(Path(k).exists() for k in ('verificar.py','pruebas.py','resultados_regresion.json','resultados_rendimiento.csv','matriz_pruebas.csv'))]
    ca={f'CA-D{i}':dict(estado='PASS' if b else 'FAIL',base=e) for i,(b,e) in enumerate(zip(conditions,ev),17)}
    trace=[]
    for v in checks:
        g=v['grupo']
        codes=[r['id'] for r in catalog if g in r['pruebas'].split()]
        if not codes:
            scope={33:[3],36:[6],37:[6,8],47:[1,2,3,4],49:[1,2,3],54:[1],58:[10]}
            codes=[key for key,(family,_,_) in cat.items.items() if family in scope.get(int(g[-2:]),range(1,11))]
        trace.append(v|dict(alcance=' '.join(codes),principios=' '.join(sorted({k for r in catalog if r['id'] in codes for k in r['principios'].split()})),
            hallazgos=' '.join(h['id'] for h in findings if g in h['pruebas'].split()),criterios=' '.join(k for k,vv in ca.items() if g in vv['base'] or k==('CA-D19' if g.startswith('PT') else 'CA-D20')),
            evidencia={'PT-D60':'A.json B.json','EX-D13':'resultados_regresion.json','EX-D14':'resultados_regresion.json','EX-D15':'resultados_rendimiento.csv','EX-D16':'antes.json despues.json revision.json'}.get(g,'A.json y B.json')))
    table('matriz_trazabilidad.csv',trace)
    save('mutaciones.json',dict(nuevas=result['mutaciones'],originales=reg['mutaciones']))
    save('resultados.json',dict(grupos=groups,criterios=ca,casos=checks,hashes=hashes,pids=pids,protegidos=len(pre['archivos']),integridad=intact))
    totals=[sum(v[k] for v in groups.values()) for k in ('esperados','ejecutados','aprobados')]
    tg=join(f"|{k}|{v['esperados']}|{v['ejecutados']}|{v['aprobados']}|{v['estado']}|" for k,v in groups.items())
    tc=join(f"|{k}|{v['estado']}|{v['base']}|" for k,v in ca.items())
    tm=join(f"|{r['id']}|{r['prueba']}|{r.get('caso',r.get('subcaso'))}|{r['detectada']}|" for r in reg['mutaciones']+result['mutaciones'])
    th=join(f"|{h['id']}|{h['tratamiento']}|{h['pruebas']}|{h['estado']}|" for h in findings)
    tr=join('|'+'|'.join(r[k] for k in ['id','completados','n','ejecutados','omitidos','total','pico_python_bytes','bytes'])+'|' for r in rc)
    files=sorted(p.name for p in root.iterdir() if p.is_file() and p.suffix in ('.py','.md','.csv','.json') and p.name not in ('manifest.json','informe_tecnico.md'))
    paths=join(f'- `{root/name}`' for name in files+['informe_tecnico.md','manifest.json','MET-01.3-EXP-02_evidencias_auditoria.zip','zip_sha256.txt'])
    text=f"""# MET-01.3-EXP-02 v1.0.0 · Informe técnico

## Dictamen
Se planificaron {totals[0]} subcasos, se ejecutaron {totals[1]} y se aprobaron {totals[2]}. Se cumplieron {sum(conditions)} de 20 criterios. {'Recomiendo aprobación del alcance sintético probado para revisión independiente D2.' if all(conditions) else 'Recomiendo investigar las discrepancias antes de aprobar.'} La decisión y el eventual cierre N3 pertenecen a MET-01.3-D2.

## Entorno y arquitectura
{platform.system()} {platform.release()} {platform.machine()}, Python {sys.version}. Intérprete local autorizado `{sys.executable}`. Solo biblioteca estándar. Se copiaron literalmente el núcleo estadístico de EXP-01, su lanzador, sus enunciados PD y el registro de variables de MET-01.2. La capa nueva contiene marco.py, series.py, operaciones.py, catalogo.py y perfiles.py. El núcleo histórico se mantiene intacto. Las correcciones temporales están en la ruta de ejecución nueva.

## Inventario y perfiles
Se reconciliaron 72 elementos descriptivos y 10 diagnósticos, en total 82. Los 42 procedimientos de EXP-01 agrupaban variantes y no eran el inventario conceptual. El recuento de 76 se descartó por instrucción metodológica. La distribución por correspondencia es {dict(Counter(v['estado'] for v in catalog))}. La muestra completa FD-01 produce {sum(v['estado']==V for v in p.results(result['perfiles'][0]).values())} resultados válidos. El ejercicio prueba una configuración sintética. La aplicabilidad efectiva de cada contrato depende de sus datos y parámetros.

CORE selecciona {len(cat.core)} elementos. FULL solicita 82. CUSTOM incorpora el marco y las dependencias de la selección. El perfil explicita solicitudes omitidas y distingue estados de ejecución y diagnóstico. Se calculan 4608 relaciones descriptivas y 640 diagnósticas, más {len(readcsv('matriz_aplicabilidad_tecnica.csv'))} relaciones de variantes que no aumentan el inventario. El marco puede ser identificado, cuantitativo o desconocido. Se contrastan las cinco coberturas de referencia y los conjuntos anidados. Véanse notas.md y los contratos para fórmulas, denominadores, ejes, condiciones y límites.

## Hallazgos
Los antecedentes y la aprobación N3 previa son información comunicada por dirección. Los contrastes locales figuran en matriz_resolucion_hallazgos.csv. Ninguna mitigación cierra definitivamente el hallazgo de origen.

|ID|Tratamiento local|Pruebas|Situación|
|---|---|---|---|
{th}

## Pruebas y controles
Las réplicas no duplican subcasos. Los 260 y 205 casos de regresión se cuentan internamente en sus controles. Las matrices detallan expectativas, resultados y alcance de trazabilidad por familia.

|Grupo|Previstos|Ejecutados|Aprobados|Estado|
|---|---|---|---|---|
{tg}

## Mutaciones y regresiones
mutaciones.json conserva control, cambio, resultado alterado y detector. Los identificadores 1 a 10 corresponden a EXP-01. Las mutaciones nuevas utilizan módulos transitorios.

|ID|Grupo|Detector|Detectada|
|---|---|---|---|
{tm}

EXP-01 ejecutó {len(reg['casos'])} casos, dos procesos, mutantes y sus doce mediciones históricas. Hashes {reg['hashes']}. MET-01.2 ejecutó {len(priorreg['subcasos'])} casos y obtuvo {priorreg['hashes']}. El resultado de identidad de componentes reutilizados fue {same}. Se contrastaron las fórmulas compartidas en PT-D50 y los perfiles en EX-D10. diferencias_versiones.csv delimita cambios autorizados. No se detectaron diferencias no autorizadas en esos contrastes. No se exige coincidencia global entre versiones.

## Reproducibilidad
Los procesos {pids} generaron A.json y B.json con SHA-256 {hashes}. El contenido incluye casos deterministas, perfiles y mutantes. Los tiempos y PID se conservan aparte. Las referencias aprobadas de FD-01 y FD-02 se mantuvieron. El oráculo confirma 21 contrastes independientes.

## Rendimiento
Las 24 filas nuevas representan {sum(int(r['completados']) for r in rc)} perfiles y {sum(int(r['observaciones']) for r in rc)} observaciones. La primera repetición de cada configuración mide el pico tracemalloc completo. Las otras miden el pico del primer perfil. Se controla el conjunto de salidas válidas por perfil. El CSV desglosa tiempos, semillas, rendimiento, listas de procedimientos y hashes. El ensayo anterior se conserva por separado.

|Escenario|Perfiles|n|Ejecutados por perfil|No pedidos|Segundos|Pico bytes|Salida bytes|
|---|---|---|---|---|---|---|---|
{tr}

## Criterios
|Criterio|Estado|Base|
|---|---|---|
{tc}

## Integridad e incidencias
Se registraron {len(pre['archivos'])} archivos antes y {len(post['archivos'])} después, con igualdad de inventarios {intact}. La carpeta tmpva8h63pl de EXP-01 devolvió acceso denegado dentro del entorno restringido. Dos listados de solo lectura con permiso adicional comprobaron que estaba vacía. La revisión de comandos y código, el aislamiento -I -B y el gancho de auditoría sustentan CA-D35. No se utilizó telemetría de red. No hubo consultas, instalaciones, autenticaciones, datos reales, cambios globales ni commits.

El primer intento del oráculo necesitó convertir la varianza de referencia a fracción para calcular r0. No cambió la expectativa. En la primera pasada PT-D58 detectó etiquetas de grupo predeterminadas al crear observaciones sin contexto. Se conservan preliminar.json y su metadato. La asignación se trasladó al fixture con agrupación explícita. La medición ya iniciada utilizó exactamente las etiquetas alternas previstas en ese fixture. El constructor estadístico y los parámetros de carga se mantuvieron. El contraste de plantillas comprobó las doce semillas. Al comparar los perfiles preliminares con los finales, FD-06 también perdió la clasificación de heterogeneidad sin evidencia y pasó a UNVERIFIED. Los demás diagnósticos y procedimientos de FD-06 se conservaron. Véase contraste_generador.json. La corrección no se extrapola a muestras reales.

No se evaluaron validez empírica, capacidad predictiva, suficiencia real, homologación con StatsHub, equivalencia comercial, preparación productiva ni cumplimiento integral de 60 minutos. Las salidas sintéticas no son recomendaciones.

## Repetición y verificación
Desde el repositorio original. La repetición crea un espacio aislado dentro del experimento y conserva la evidencia base. La carpeta restringida requiere la comprobación separada descrita en protocolo.md.

```powershell
Set-Location -LiteralPath '{root}'
& '{sys.executable}' -I -B local.py verificar.py
& '{sys.executable}' -I -B local.py repetir.py
```

## Entregables
{paths}
"""
    Path('informe_tecnico.md').write_text(text,encoding='utf8')
    save('manifest.json',{name:hashfile(name) for name in files+['informe_tecnico.md']})
    print(totals,sum(conditions),len(files))
if __name__=='__main__':report()




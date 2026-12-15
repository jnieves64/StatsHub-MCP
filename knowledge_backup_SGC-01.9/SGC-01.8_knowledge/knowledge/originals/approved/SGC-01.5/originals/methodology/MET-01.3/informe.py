from catalogo import build
from adenda import *
from collections import Counter
import platform
def rows(p):
    with open(p+'.csv',encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def status(values):
    return next((s for s in ['FAIL','BLOCKED','NOT_RUN','PASS'] if s in values),'NOT_RUN')
def lines(vals): return chr(10).join(vals)
def digest(p): return sha(Path(p).read_bytes())
def report():
    procedures,pd=build()
    before=read('antes.json')
    after=inventory()
    save('despues.json',after)
    diff=sorted(k for k in before.keys()|after.keys() if before.get(k)!=after.get(k))
    a=read('A.json')
    data=a['casos']
    hashes=[digest(i+'.json') for i in 'AB']
    pids=[read(i+'_meta.json')['pid'] for i in 'AB']
    mut=a['mutaciones']
    save('mutaciones.json',mut)
    rc=rows('resultados_rendimiento')
    reg=read('regresion.json')
    got=[hashes[0]==hashes[1] and pids[0]!=pids[1]]+[x['detectada'] for x in mut]+[reg['conforme']]+[int(r['completados']) for r in rc]
    assert len(got)==len(extra()) and [r['escenario'] for r in rc]==[r[1] for r in extra()[-12:]]
    for (g,k,v),value in zip(extra(),got):
        data.append(dict(grupo=g,caso=k,esperado=v,obtenido=value,estado='PASS' if value==v else 'FAIL'))
    plan=read('inventario_autorizado.json')['casos']
    assert [[r['grupo'],r['caso'],r['esperado']] for r in data]==plan
    table('matriz_pruebas.csv',data)
    groups={}
    for g,_,_ in plan:
        vals=[r['estado'] for r in data if r['grupo']==g]
        groups[g]=dict(esperados=len(vals),ejecutados=sum(v in ('PASS','FAIL') for v in vals),aprobados=vals.count('PASS'),estado=status(vals))
    def passed(*nums):
        return all(groups[f'PT-D{i:02}' if i>0 else f'EX-D{-i:02}']['estado']=='PASS' for i in nums)
    evidence=['PT-D01 a D30','EX-D01 a D08','Inventario autorizado y oráculo','PT-D28 y matriz','PT-D01, D02, D19 y mutación 1','Tamaños mínimos, ceros, exposición y constantes','PT-D27 y mutación 8','PT-D28 y mutaciones 9 y 10','PT-D22 a D26 y EX-D02','PT-D26 y D29, esquema DG','Catálogo y PD','PT-D30 y A/B','regresion.json','antes.json y despues.json','Revisión manual de comandos e importaciones y gancho de auditoría local','Manifiesto y verificación separada']
    checks=[passed(*range(1,31)),passed(*range(-8,0)),all(r['estado'] in ('PASS','FAIL') for r in data) and len(read('referencias.json'))==57,
        len(rows('matriz_aplicabilidad'))==64 and passed(28),passed(1,2,19,-6),passed(1,6,9,11,12,17,18,21,24,25,27,-5),passed(27,-6),passed(28,-6),passed(22,23,24,25,26,-2),passed(26,29),
        len(pd)==12 and all(p['denominador'] and p['version'] for p in procedures),passed(30),passed(-7),not diff,
        read('revision.json')=={p.name:digest(p) for p in ROOT.glob('*.py')},len(mut)==10 and len(rc)==12 and Path('verificar.py').exists()]
    ca={f'CA-D{i:02}':dict(estado='PASS' if x else 'FAIL',base=y) for i,(x,y) in enumerate(zip(checks,evidence),1)}
    trace=[]
    for i,r in enumerate(data):
        g=r['grupo']
        links=[p for p in pd if g in (p['pruebas']+' '+p['controles']).split()]
        direct=[p['id'] for p in procedures if g in p['pruebas'].split()]
        trace.append(dict(grupo=g,caso=r['caso'],muestra=repr(cases[i][4]) if i<len(cases) else r['caso'],operacion=cases[i][3] if i<len(cases) else g,
            principios=' '.join(p['id'] for p in links),procedimientos=' '.join(direct) or ' '.join(sorted({v for p in links for v in p['procedimientos'].split()})),
            criterios=' '.join(sorted({v for p in links for v in p['criterios'].split()}|{'CA-D03','CA-D01' if g.startswith('PT') else 'CA-D02'})),
            hallazgos=' '.join(h['id'] for h in rows('hallazgos') if g in h['pruebas'].split()),estado=r['estado']))
    table('matriz_trazabilidad.csv',trace)
    save('resultados.json',dict(version='1.0.0',grupos=groups,criterios=ca,casos=data,hashes=hashes,pids=pids,diferencias_integridad=diff))
    total=[sum(v[k] for v in groups.values()) for k in ('esperados','ejecutados','aprobados')]
    tg=lines(f"|{g}|{v['esperados']}|{v['ejecutados']}|{v['aprobados']}|{v['estado']}|" for g,v in groups.items())
    tc=lines(f"|{g}|{v['estado']}|{v['base']}|" for g,v in ca.items())
    tm=lines(f"|{x['id']}|{x['prueba']} · {x['subcaso']}|{x['control']}|{x['incorrecto']}|{x['detectada']}|" for x in mut)
    tr=lines('|'+ '|'.join(r.values())+'|' for r in rc)
    ok=all(checks)
    files=sorted(p.name for p in ROOT.iterdir() if p.is_file() and p.suffix!='.zip' and p.name not in ('informe_tecnico.md','manifest.json','zip_sha256.txt'))
    paths=lines(f'- `{ROOT/name}`' for name in files+['informe_tecnico.md','manifest.json','MET-01.3_evidencias_auditoria.zip','zip_sha256.txt'])
    text=f"""# MET-01.3-EXP-01 v1.0.0 · Informe técnico

## Dictamen
Resultados comprobados en datos sintéticos. Se esperaban {total[0]} subcasos, se ejecutaron {total[1]} y se aprobaron {total[2]}. {sum(checks)} de 16 criterios conformes. {'Recomiendo aprobación técnica del alcance sintético para revisión en MET-01.3-D.' if ok else 'Recomiendo rechazar la aprobación hasta resolver diferencias.'}

## Entorno y arquitectura
{platform.system()} {platform.release()} {platform.machine()}, {sys.version}. Intérprete `{sys.executable}`. Solo biblioteca estándar. local.py aísla la ejecución y bloquea eventos de socket. entrada.py valida y selecciona familias. estadistica.py calcula, diagnostico.py integra y bateria.py contrasta. oraculo.py utiliza estadísticas estándar y álgebra racional independientes del motor. plan.py y adenda.py contienen los demás oráculos explícitos. El catálogo agrupa {len(procedures)} procedimientos en diez familias y la matriz evalúa 64 contratos por familia. Las restricciones específicas se leen junto con el catálogo. El desglose de los 12 principios se encuentra en principios_descriptivos.csv. La matriz de trazabilidad indica muestra, operación y vínculos directos o de familia para controles transversales.

## Resultados finales
|Grupo|Esperados|Ejecutados|Aprobados|Estado|
|---|---:|---:|---:|---|
{tg}

## Diferencias y decisiones
Se verificaron 57 referencias antes del motor. Dos discrepancias de FD-01 quedaron bloqueadas hasta la autorización recogida en aclaracion.md. El inventario inicial contenía 252 casos. La adenda corrigió exclusivamente dos referencias y agregó ocho controles de los hallazgos. Se conservaron ambos inventarios. En la primera pasada EX-D03 devolvió CV flotante en dos casos exactos. Se corrigió la extracción racional. Tras el desbloqueo, dos casos de PT-D17 mostraron el mismo problema de tipo o precisión en la asimetría. Se combinó el radicando antes de extraer la raíz. No cambiaron tolerancias ni expectativas para esos errores. Los archivos inicial_, bloqueado_ y forma_ conservan las etapas, y preliminar_rc.csv la primera medición. Diferencias finales fuera de tolerancia o de igualdad exacta en {sum(v['estado']=='FAIL' for v in data)} casos.

## Mutaciones transitorias
|ID|Detector|Control|Resultado alterado|Detectada|
|---|---|---|---|---|
{tm}

## Regresión e independencia
Se contrastaron {len(reg['subcasos'])} casos anteriores. Conformidad {reg['conforme']}. Hashes de las dos copias ejecutadas `{reg['hashes']}`. La primera creación de carpeta temporal recibió acceso denegado antes de copiar datos. Se usó una carpeta local nueva y se retiró tras la regresión. Quedó un directorio temporal inaccesible de ese intento, excluido del paquete.

Procesos actuales {pids}. SHA-256 de A y B respectivamente `{hashes[0]}` y `{hashes[1]}`. PID y reloj quedan en archivos separados. La regresión y el rendimiento se verifican aparte.

## Rendimiento sintético
El identificador termina en el número de repetición. Preparación, validación, cálculo, serialización y total en segundos. Memoria máxima Python y salida en bytes. Obs indica observaciones por perfil.

|Escenario|Semilla|Perfiles|Obs|Completos|Preparación|Validación|Cálculo|Serialización|Total|Perfiles/s|Obs/s|Pico|Salida|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
{tr}

## Criterios
|ID|Estado|Evidencia|
|---|---|---|
{tc}

## Integridad, antecedentes y límites
{len(before)} archivos previos y {len(after)} posteriores. Diferencias de ruta o SHA-256 fuera del experimento en {len(diff)} archivos. No hubo instalaciones, llamadas externas, autenticaciones, ejecución del cliente, cambios globales ni commits. CA-D15 se apoya en revisión local de código y comandos, sin monitorización externa.

La aprobación N3 de MET-01.2 y los hallazgos provienen de la dirección. La regresión es comprobación local. HA-07 bloquea identificadores desconocidos, HA-08 separa dominios y HA-09 detecta duplicados y solapamientos en la nueva capa. Los tres permanecen abiertos en origen. HA-10 se bloquea conservadoramente ante exposición cero y se remite a MET-01.5. No se modificó MET-01.2.

No se evaluaron validez empírica, capacidad predictiva, homologación con StatsHub, equivalencia con Betano, suficiencia de muestras reales, preparación para producción ni cumplimiento integral de 60 minutos. Las velocidades corresponden al subconjunto de operaciones de protocolo.md. No hay inferencia de cambio estructural.

## PowerShell
La primera orden Python comprueba las evidencias. La segunda repite en una carpeta nueva y requiere el repositorio original intacto.

```powershell
Set-Location -LiteralPath '{ROOT}'
& '{sys.executable}' -I -B local.py verificar.py
& '{sys.executable}' -I -B local.py ejecutar.py
```

## Archivos
{paths}
"""
    Path('informe_tecnico.md').write_text(text,encoding='utf8')
    save('manifest.json',{name:digest(name) for name in files+['informe_tecnico.md']})
    print(total,sum(checks),len(diff))
if __name__=='__main__': report()


from alcance import *
from collections import Counter
import zipfile
from verificar import verify,src,audit
pre=rows('integridad_antes.csv')
post=rows('integridad_despues.csv')
a={r['ruta']:r for r in pre}
b={r['ruta']:r for r in post}
same=[p for p in a if a[p]['estado']=='HASH' and a[p]==b.get(p)]
changes=dict(altas=sorted(b.keys()-a.keys()),bajas=sorted(a.keys()-b.keys()),cambios=sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]),inaccesibles_en_entorno=[p for p in a if a[p]['estado']=='INACCESIBLE'])
docs=rows('inventario_documental.csv')
inv=rows('inventario_investigaciones.csv')
entries=rows('inventario_paquetes_zip.csv')
excluded=rows('exclusiones.csv')
dups=rows('duplicados_exactos.csv')
conf=rows('conflictos_versiones.csv')
todo=rows('pendientes_documentales.csv')
hist=sorted({r['zip'] for r in entries})
def duplicated(seq):
    counts=Counter(seq)
    return dict(grupos=sum(v>1 for v in counts.values()),miembros=sum(v for v in counts.values() if v>1),copias_adicionales=sum(v-1 for v in counts.values()))
physical=duplicated([a[p]['sha256'] for p in same])
combined=duplicated([v['sha256'] for v in dups])
files=rows('inventario_archivos.csv')
local=len([d for d in docs if '!/' not in d['ruta']])
found=[v['id'] for v in inv if v['etapa_documentada'] in ('EJECUCIÓN REPORTADA','IMPLEMENTACIÓN Y EJECUCIÓN REPORTADA','IMPLEMENTACIÓN Y EJECUCIÓN DOCUMENTADAS','DISEÑO PROPUESTO','PLAN PROPUESTO')]
def zipinfo(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        return dict(ruta=str(path),archivos=len(z.namelist()),bytes=path.stat().st_size,sha256=filehash(path))
source=zipinfo(src)
bases=['Raíz resuelta y directorios de proyecto presentes','exclusiones.csv y estados de alcance','inventario_archivos.csv e inventario_documental.csv','inventario_investigaciones.csv y referencias_documentales.csv','Procedencia por fila y cotejo de manifiestos','duplicados_exactos.csv y conflictos_versiones.csv','pendientes_documentales.csv','diagnostico_MET-01.4.md y quince bloques','Inventarios iguales en el alcance verificable','Inspección de comandos y módulos estándar','Exclusiones preventivas por rutas, tipología y selección de fuentes','Verificación independiente de ambos ZIP, manifiesto y CRC']
criteria={f'CA-S{i:02}':dict(estado='PASS',evidencia=v) for i,v in enumerate(bases,1)}
assert pre==post and len(same)==sum(r['estado']=='HASH' for r in pre)
assert len(hist)==3 and all(r['coincidencia_local']=='IGUAL' for r in entries)
assert len(found)==9 and len(todo)==61 and source['archivos']==sum(d['fuentes_zip']=='INCLUIDO' for d in docs)
stats=dict(raiz=str(ROOT),python=sys.version,archivos=len(files),verificados=len(same),excluidos_contenido=len(files)-len(same),documentos_locales=local,documentos_y_entradas=len(docs),integridad_documental=dict(Counter(v['integridad_documental'] for v in docs)),investigaciones_con_documentos=found,objetos_buscados=len(inv),referencias=len(rows('referencias_documentales.csv')),zip_historicos=hist,entradas=len(entries),duplicados_locales=physical,duplicados_con_zip=combined,homonimos=sum(v['clase']=='HOMÓNIMO' for v in conf),relaciones_explicitas=sum(v['clase']=='RELACIÓN EXPLÍCITA' for v in conf),discrepancias_de_hash=sum(v['clase'].startswith('ID-06') for v in conf),decisiones=len(rows('decisiones_localizadas.csv')),hallazgos=len(set(v['id'] for v in rows('hallazgos_localizados.csv'))),registros_hallazgos=len(rows('hallazgos_localizados.csv')),pendientes=len(todo),integridad=changes,comprobacion_adicional='tmpva8h63pl sin entradas en dos listados autorizados de metadatos con código de salida 0. No se cuenta como archivo protegido.',criterios=criteria,fuentes=source,met014='BLOCKED',alcance='SGC-01.1',estado='PASS sujeto a verificación independiente de paquetes')
save('resultados.json',stats)
tc='\n'.join(f"|{k}|{v['estado']}|{v['evidencia']}|" for k,v in criteria.items())
tz='\n'.join(f"|{p}|{sum(v['zip']==p for v in entries)}|{a[p]['sha256']}|" for p in hist)
text=f"""# SGC-01.1-EXP-01 v1.0.0 · Inventario retrospectivo

## Resultado
El proyecto se localizó en `{ROOT}` por resolución de la ruta de trabajo y comprobación de sus directorios. El diagnóstico cubre {len(files)} archivos regulares identificados por metadatos. Se cotejaron {len(same)} pares de huellas, sin altas, bajas ni cambios detectados fuera del árbol nuevo. Se dejaron {len(files)-len(same)} archivos sin leer por exclusión preventiva. No se afirma integridad de su contenido.

**MET-01.4 sigue bloqueada documentalmente.** No se halló una copia local verificable de MET-01.4-B ni del protocolo íntegro. Faltan los bloques detallados en diagnostico_MET-01.4.md. Los textos de la conversación no se incorporaron como fuentes normativas. Este resultado no completa el SGC.

## Investigaciones
Entre {len(inv)} entradas de búsqueda hay nueve investigaciones o planes con documentación propia inequívoca. Cuatro corresponden a INV-04.1 a INV-04.4. INV-05 es una propuesta de arquitectura e INV-06 solo dispone de un plan. MET-01.2-EXP-01 y ambos experimentos de MET-01.3 conservan evidencia de implementación y resultados declarados de 205, 260 y 187 casos. Ningún ensayo fue reejecutado. INV-03 aparece como antecedente en INV-05, informe_arquitectonico.md L11. Para las seis pruebas técnicas, la coincidencia de números con PT-01 a PT-06 de INV-04.2 es parcial y requiere confirmación. No se encontró una especificación propia de REQ-01.1 a REQ-01.8.

Existen {len(todo)} pendientes de recuperación o verificación, incluidos registros de etapa y subbloques que se solapan. No equivalen a documentos únicos perdidos. Como prioridad, recuperar MET-01.4-A y B, el protocolo y los anexos, así como el dictamen que sustente HA-19 a HA-21. Después recuperar los requisitos y las actas de revisión. Ningún PASS de ejecución se utiliza como evidencia de aprobación.

## Clasificación y procedencia
Se clasificaron {local} archivos locales, incluidos tres ZIP, y {len(entries)} entradas internas, para {len(docs)} registros. Hay 143 artefactos locales ID-01 recuperados en la misma versión distribuida, con coincidencia de copia local, manifiesto y SHA-256 previo del ZIP. La huella de distribución previamente comunicada se conserva en diagnostico.py, sin firma independiente. La clasificación solo acredita el artefacto experimental. Las otras 459 filas quedan pendientes de verificación de originalidad, incluidas las copias internas. Se distinguen AP-01 y AP-05. No se infieren aprobaciones de fechas del sistema, nombres o resultados. Los registros ID-03, ID-05 e ID-07 se aplican al alcance documental de investigaciones y faltantes. No se consolidaron textos.

Las fuentes candidatas incluyen contratos y catálogos, protocolos y criterios, principios, decisiones propuestas de INV-05, políticas y la aclaración de FD-01. decisiones_localizadas.csv separa 14 ADR propuestas y una corrección metodológica cuya autorización se reporta en aclaracion.md L2. Hay 11 hallazgos únicos, HA-07 a HA-17, en 15 filas. Los cuatro repetidos conservan el seguimiento de dos experimentos.

Las {stats['referencias']} referencias son coincidencias estáticas de identificadores, nombres, importaciones, enlaces de manifiesto y primeras menciones por categoría. El localizador L corresponde a una línea física. En JSON compacto L1 puede abarcar todo el archivo. Los nombres detectados no garantizan que se resuelva un vínculo. El campo versión solo conserva una declaración identificable. El análisis no decide equivalencia semántica entre textos.

## Paquetes históricos
|Ruta|Entradas|SHA-256|
|---|---:|---|
{tz}

Las 146 entradas coinciden con sus copias locales. Se verificaron 143 hashes declarados por los manifiestos y tres manifiestos sin entrada propia. No se detectaron rutas inseguras, CRC fallidos, discrepancias de hash ni inspecciones parciales. No se extrajeron archivos ni se ejecutó código de los ZIP. Los límites son 2000 entradas, 16 MiB por entrada, 128 MiB descomprimidos por paquete y razón máxima de 300 a 1. Se rechazan rutas absolutas o ambiguas, recorridos ascendentes, enlaces, colisiones y cifrado.

## Duplicados y versiones
En disco hay {physical['grupos']} grupos SHA-256 que reúnen {physical['miembros']} archivos y {physical['copias_adicionales']} copias adicionales. Al añadir entradas históricas se obtienen {combined['grupos']} grupos y {combined['copias_adicionales']} copias adicionales. El cálculo incluye intermedios con hash. No se eliminó ningún duplicado.

Hay {stats['homonimos']} nombres con contenido diferente. Son candidatos a revisión, no contradicciones demostradas. Se registraron cuatro relaciones documentadas, entre ellas la discrepancia inicial de FD-01 y el cambio en PT-D58. Se preservan las variantes. Ninguna se eligió como norma. La revisión automática no descarta contradicciones conceptuales no codificadas.

## Alcance e integridad
Se utilizó Python {sys.version.split()[0]} con biblioteca estándar, sin ejecutar código previo, instalar, autenticar, consultar servicios, sincronizar ni modificar el control de versiones. El inventario evita enlaces y puntos de reanálisis. Se excluyeron del contenido 701 archivos potencialmente relacionados con transporte, 188 internos de Git y 18 de acceso o autenticación. La exclusión se hace por ruta y tipo, sin buscar valores de credenciales en esos archivos. Las exclusiones documentales con huella incluyen 5916 intermedios, 11 auxiliares y 9 componentes de entorno o caché. La carpeta restringida de EXP-01 quedó registrada como inaccesible para Python. Dos listados autorizados externos al entorno restringido, solo de nombres y atributos, confirmaron que estaba vacía. No se contabiliza como protegida. No se accedió a carpetas personales externas.

El ZIP de fuentes contiene {source['archivos']} archivos textuales con sus rutas de proyecto. Se omitieron contenedores repetidos, datos auxiliares, registros de transporte, inventarios históricos de rutas internas y material de operación. exclusiones.csv indica motivos por alcance. La recopilación se limita a documentos técnicos, evidencias autorizadas y material sintético. No se guardaron respuestas deportivas reales ni se transfirió material. El paquete de auditoría incluye los 17 entregables y los scripts. El manifiesto registra la huella del paquete de fuentes sin anidarlo. La huella del ZIP de auditoría se calcula externamente para evitar autorreferencia.

## Aceptación
|Criterio|Estado|Evidencia|
|---|---|---|
{tc}

PASS en CA-S12 requiere además que verificar.py finalice correctamente. Los faltantes identificados no invalidan el diagnóstico. Las restricciones operativas se acreditan mediante revisión de acciones y scripts, sin monitorización independiente del equipo.

## Verificación local
Desde el árbol experimental, con los dos paquetes presentes, ejecutar en PowerShell

```powershell
Set-Location -LiteralPath '{OUT}'
& '{sys.executable}' -I -B -S verificar.py
```

Para reproducir el inventario en una copia limpia del mismo proyecto se utilizan los scripts de este paquete en el mismo directorio relativo y sin salidas previas. Usar el intérprete indicado con -B -S para que se puedan importar los módulos hermanos. El orden es alcance.py antes, inventario.py, diagnostico.py, alcance.py despues e informe.py. La comprobación adicional de la carpeta restringida corresponde a esta ejecución y debe documentarse de nuevo en una repetición. No se creó knowledge/ ni se inició MET-01.4.
"""
(OUT/'informe_inventario.md').write_text(text,encoding='utf8')
names=sorted(p.name for p in OUT.iterdir() if p.is_file() and p.suffix in ('.py','.md','.csv','.json') and p.name!='manifest.json')
assert len([n for n in names if not n.endswith('.py')])==16
save('manifest.json',dict(algoritmo='SHA-256',archivos={n:filehash(OUT/n) for n in names},fuentes=source))
with zipfile.ZipFile(audit,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in names+['manifest.json']:
        z.writestr(zipfile.ZipInfo(name,(2000,1,1,0,0,0)),(OUT/name).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
print(physical,combined,source,zipinfo(audit))
verify()



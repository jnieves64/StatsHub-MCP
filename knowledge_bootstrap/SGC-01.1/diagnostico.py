from alcance import *
from collections import Counter
pending='PENDIENTE_VERIFICACIÓN'
ap='AP-05 APROBACIÓN_NO_VERIFICADA'
proposal='AP-01 PROPUESTA'
missing='ID-07 NO_LOCALIZADO'
mentioned='ID-05 REFERENCIADO'
partial='ID-03 PARCIAL'
summary='ID-04 RESUMIDO'
inv=[];todo=[]
docs=rows('inventario_documental.csv')
refs=[r for r in rows('referencias_documentales.csv') if r['tipo'] not in ('Evidencia de investigación o antecedente','Registro de decisión','Hallazgo registrado')]
docmap={r['ruta']:r for r in docs}
def add(key,stage='SIN EVIDENCIA LOCAL',source='',status=missing,why='Sin coincidencia inequívoca en las fuentes autorizadas',approval=ap,audit='Sin acta localizada',result=''):
    if source:
        assert source.split(' L')[0] in docmap,source
    inv.append(dict(id=key,etapa_documentada=stage,integridad=status,aprobacion=approval,evidencia=source,resultado_reportado=result,auditoria=audit,limites=why))
    if status not in (pending,) or not source:
        todo.append(dict(objeto=key,estado=status,fuente=source,necesidad=why,prioridad='alta' if key.startswith('MET-01.4') else 'documental'))
for n in range(1,7):
    add(f'Prueba técnica {n:02}','CASO LOCALIZADO, EQUIVALENCIA PENDIENTE',f'research/INV-04.2/informe_tecnico.md L{10+n}',partial,
        f'PT-{n:02} pertenece a INV-04.2. Falta confirmar su correspondencia con la prueba histórica y localizar el protocolo autónomo.',result='APROBADA en la tabla de ensayo')
for n in (1,2,7,8):add(f'INV-{n:02}')
add('INV-03','ANTECEDENTE CITADO','research/INV-05/informe_arquitectonico.md L11',mentioned,'Recuperar informe original. Se conserva un antecedente atribuido al usuario.')
add('INV-04','SUBDIVISIONES LOCALIZADAS','research/INV-05/fuentes.md L8',partial,'Se recuperan .1 a .4. No se identificó formulación independiente de la serie matriz.')
for i,title in enumerate(['Pruebas locales documentadas, sin confirmar operación real','PT-01 a PT-12 reportadas','16 pruebas obligatorias reportadas','20 de 20 obligatorias reportadas'],1):
    src=f'research/INV-04.{i}/informe_tecnico.md'
    add(f'INV-04.{i}','EJECUCIÓN REPORTADA' if i==1 else 'IMPLEMENTACIÓN Y EJECUCIÓN REPORTADA',src+(' L54' if i==1 else ' L11' if i==2 else ' L3'),pending,'Informe y resultados locales. Sin reejecutar el estudio.',result=title)
add('INV-05','DISEÑO PROPUESTO','research/INV-05/informe_arquitectonico.md L1',pending,'Arquitectura candidata y 14 ADR en propuesta.',proposal)
add('INV-06','PLAN PROPUESTO','research/INV-05/plan_INV-06.md L1',pending,'Sin evidencia local inequívoca de ejecución del piloto.',proposal)
for i in range(1,9):add(f'REQ-01.{i}')
for i in range(1,17):
    key=f'MET-01.{i}'
    if i in (2,3):
        add(key,'SERIE CON EXPERIMENTOS',f'methodology/{key}/informe_tecnico.md L1',partial,'Recuperar formulación matriz, decisión y acta de aprobación. Véanse las filas de experimentos.')
    elif i==5:add(key,'REMITIDA A INVESTIGACIÓN POSTERIOR','methodology/MET-01.3-EXP-02/informe_tecnico.md L22',mentioned,'Remisión de HA-10. Falta documento propio.')
    else:add(key)
for key,folder,n in [('MET-01.2-EXP-01','MET-01.2',205),('MET-01.3-EXP-01','MET-01.3',260),('MET-01.3-EXP-02','MET-01.3-EXP-02',187)]:
    path='methodology/'+folder+'/'
    j=json.loads((ROOT/(path+'resultados.json')).read_bytes())
    assert len(j.get('casos',j.get('subcasos',[])))==n
    add(key,'IMPLEMENTACIÓN Y EJECUCIÓN DOCUMENTADAS',path+'informe_tecnico.md L4',pending,
        'N3 referido por MET-01.3/informe_tecnico.md L114. Sin acta original.' if n==205 else 'Dictamen técnico sujeto a revisión. Sin acta original.',
        audit='Paquete histórico presente. Su existencia no demuestra auditoría ni aprobación.',result=f'{n} casos en resultados.json')
for key in ['MET-01.4-A','MET-01.4-B','MET-01.4-EXP-01']:add(key)
add('MET-01.2-C','REFERENCIA EN CONTRATO','methodology/MET-01.2/catalogo_variables.json L48',mentioned,'El campo fuente remite a la definición. Recuperar el documento completo.')
add('MET-01.2-D','ANTECEDENTE DE AUDITORÍA','methodology/MET-01.3/informe_tecnico.md L114',partial,'Hay constancia secundaria de N3 y hallazgos. El identificador D procede del encargo y el contexto, no se recuperó el acta.')
for folder,key in [('MET-01.3','MET-01.3-D'),('MET-01.3-EXP-02','MET-01.3-D2')]:
    add(key,'REVISIÓN MENCIONADA',f'methodology/{folder}/informe_tecnico.md L4',mentioned,'Falta el dictamen independiente completo. La remisión a revisión no acredita que se haya efectuado.')
for r in inv:
    if r['evidencia']:
        path,loc=r['evidencia'].rsplit(' ',1)
        refs.append(dict(origen=path,localizador=loc,tipo='Evidencia de investigación o antecedente',referencia=r['id']))
for name,kind in [('decisiones_localizadas.csv','Registro de decisión'),('hallazgos_localizados.csv','Hallazgo registrado')]:
    for r in rows(name):
        refs.append(dict(origen=r['ruta'],localizador='L'+r.get('lineas',r.get('linea')),tipo=kind,referencia=r['id']))
table('inventario_investigaciones.csv',inv)
table('referencias_documentales.csv',refs)
# Registros de los nomencladores MET-01.4 sin adjudicar la numeración reutilizada.
rx=re.compile(r'\b(?:MET[-_ ]?01[._-]4(?!\d)|MP-\d{2}(?:\.\d{2})?|PS-\d\d|(?:CM|AM|IC)-M\d\d|FM-\d\d|HA-(?:19|20|21))\b',re.I)
hits=[]
collisions=[]
for path,r in docmap.items():
    if '!/' in path or path.endswith('.zip'):continue
    t=(ROOT/path).read_text(encoding='utf-8-sig',errors='replace')
    found={m.group() for m in rx.finditer(t)}
    if found:hits.append([path,sorted(found)])
    if re.search(r'\b(?:PT|EX|CA|MUT)-M\d\d\b',t):collisions.append(path)
assert not hits,hits
blocks=[
 ('Elementos MP',67,'El encargo enumera las nueve familias y sus elementos. No se localizó la formulación B con reglas completas.'),
 ('Principios PS',20,'Faltan enunciados oficiales. PD y PM corresponden a otras etapas.'),
 ('Convenciones CM-M',10,'No se localizaron las diez convenciones numeradas.'),
 ('Indicadores IC-M',8,'Las razones de ejemplo no identifican los ocho contratos.'),
 ('Decisiones AM-M',12,'No se localizaron las doce decisiones.'),
 ('Fixtures FM',12,'El encargo refiere valores principales. Faltan los fixtures normativos completos.'),
 ('Filtros F1, F2, F3','sin recuento','Se mencionan en el encargo. No se recuperó la definición íntegra de operadores y políticas.'),
 ('Contratos de ventanas y ponderaciones','sin recuento','Hay antecedentes descriptivos en MET-01.3. No se identificó una formulación propia de MET-01.4.'),
 ('Pruebas PT-M',40,'Se conoce el índice del encargo. Los códigos M de MET-01.2 no prueban cobertura en MET-01.4.'),
 ('Controles EX-M',10,'Faltan contratos completos con su adscripción a MET-01.4.'),
 ('Mutaciones MUT-M',15,'El listado del encargo no constituye evidencia local de pruebas ejecutadas.'),
 ('Criterios CA-M',24,'El encargo resume los criterios. Falta formulación normativa.'),
 ('Entregables de la sección 23',22,'No hay lista nominal recuperada.'),
 ('Especificación normativa MET-01.4-B',1,'Se requiere el texto íntegro aprobado, con versión y constancia de aprobación.'),
 ('Protocolo MET-01.4-EXP-01',1,'El texto conversacional suministrado no se encontró como documento local verificable.')]
for label,total,note in blocks:
    todo.append(dict(objeto='MET-01.4 / '+label,estado=missing,fuente='Inventario documental local y ZIP cotejados',necesidad=note,prioridad='alta'))
for i in range(19,22):todo.append(dict(objeto=f'HA-{i}',estado=missing,fuente='Sin registro local inequívoco',necesidad='Recuperar dictamen original y referencia de etapa.',prioridad='alta'))
table('pendientes_documentales.csv',todo)
lines='\n'.join(f'|{name}|{n}|ID-07|{why}|' for name,n,why in blocks)
(OUT/'diagnostico_MET-01.4.md').write_text(f"""# Disponibilidad documental de MET-01.4

**BLOCKED para una futura ejecución normativa.** Este diagnóstico se limita al repositorio. La solicitud conversacional describe parte del alcance y menciona referencias, pero no aporta un documento local verificable dentro de la raíz. No se transcribió como norma ni se inició el experimento.

Se buscaron variantes de MET-01.4, identificadores MP, PS, CM-M, IC-M, AM-M, FM y HA-19 a HA-21 en las fuentes documentales legibles. Las 146 entradas de los ZIP son idénticas a sus homólogas locales. La búsqueda de identificadores propios no obtuvo coincidencias. En {len(collisions)} archivos aparecen identificadores compartidos PT-M, EX-M, CA-M o MUT-M. El contexto de otras investigaciones impide asignarlos a esta etapa.

|Bloque|Recuento solicitado|Estado en disco|Evidencia parcial o ausencia|
|---|---:|---|---|
{lines}

## Antecedentes aprovechables
El catálogo de MET-01.2 contiene contratos de variables. Los perfiles, series y contrato de cobertura de MET-01.3-EXP-02 son antecedentes metodológicos. Ninguno sustituye las definiciones específicas de muestras históricas. Los hallazgos locales individualizados abarcan HA-07 a HA-17. Los estados de una investigación no se trasladan a otra.

## Prioridad
Recuperar MET-01.4-B íntegra y su autorización, el protocolo experimental y los anexos. Contrastar después MET-01.4-A y las decisiones de auditoría. La falta de evidencia se refiere al corpus accesible y no acredita inexistencia fuera del repositorio. No se reconstruyeron requisitos ausentes.
""",encoding='utf8')
print(len(inv),len(todo),len(collisions),Counter(v['etapa_documentada'] for v in inv))



# Las huellas de distribución fueron comunicadas antes del presente inventario.
expected={'MET-01.2':'ff46bf768242b3d0f15ad0e941d20371f8c6409d98d29a7c606f3a5adc331cf2',
'MET-01.3':'d71c498f926638aa45ddbad37adc210584263090cddeaf7665a2be1e91dcbbfe',
'MET-01.3-EXP-02':'8551ad5335c3c2f7daf649cbc8e411c3ce7064b93c69d60843d787c7825d7ff4'}
for r in rows('inventario_paquetes_zip.csv'):
    p=Path(r['zip'])
    assert expected[p.parent.name]==r['sha256_zip']
    if r['coincidencia_manifiesto']==r['coincidencia_local']=='IGUAL':
        d=docmap[(p.parent/r['entrada']).as_posix()]
        assert d['sha256']==r['sha256'] and d['contraste']=='IGUAL'
        d['integridad_documental']='ID-01 ORIGINAL'
        d['limitaciones']='Artefacto del experimento recuperado íntegramente. ZIP histórico con huella previa, manifiesto y copia iguales. Sin certificar la autoría o autoridad normativa.'
for d in docs:
    if '!/' in d['ruta']:d['limitaciones']='Copia de contenedor cotejada con archivo local. Ver la fila local para el estado del artefacto.'
table('inventario_documental.csv',docs)
for r in inv:
    if r['id']=='INV-04.1':r['auditoria']='Auditoría técnica citada en research/INV-05/fuentes.md L8. No acredita una aprobación independiente.'
table('inventario_investigaciones.csv',inv)


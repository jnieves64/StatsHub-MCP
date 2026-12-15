from alcance import *
from collections import Counter,defaultdict
import zipfile,io,ast
from pathlib import PurePosixPath
SRC='SGC-01.1_fuentes_documentales.zip'
AUD='SGC-01.1_evidencias_auditoria.zip'
prior=rows('integridad_antes.csv')
hashed={r['ruta']:r['sha256'] for r in prior if r['estado']=='HASH'}
available={r['ruta']:r for r in prior if r['estado']=='HASH' and not r['motivo']}
pending='PENDIENTE_VERIFICACIÓN'
ap='AP-05 APROBACIÓN_NO_VERIFICADA'
docs=[];refs=[];omitted=[];archives=[];decisions=[];findings=[];versions=[]
texts={};objects={};members={};known={};sources={}
def omit(path,scope,reason):
    omitted.append(dict(ruta=path,alcance=scope,motivo=reason))
def research(path):
    a=path.split('/')
    if path=='research/INV-05/plan_INV-06.md':return 'INV-06'
    if a[0] in ('methodology','research'):
        return {'MET-01.3':'MET-01.3-EXP-01','MET-01.2':'MET-01.2-EXP-01'}.get(a[1],a[1])
    return 'Proyecto'
def kind(path):
    name=Path(path).name.lower()
    if name.endswith('.zip'):return 'Paquete histórico'
    if 'evidencias/' in path:return 'Evidencia de ejecución o copia de regresión'
    if name.startswith(('forma_','inicial_','bloqueado_','preliminar')):return 'Evidencia preliminar'
    for needle,title in [('manifest','Manifiesto'),('protocolo','Protocolo'),('informe','Informe'),('criterios','Criterios'),('fuentes','Bibliografía'),('decisiones','Decisiones'),('aclaracion','Aclaración'),('hallazgos','Hallazgos'),('contrato','Contrato'),('variables','Registro de variables'),('fixture','Fixture'),('oraculo','Oráculo'),('principios','Principios'),('plan_inv','Plan'),('resultados','Resultados'),('regresion','Regresión'),('matriz','Matriz'),('catalogo','Catálogo'),('arquitectura','Arquitectura'),('prueba','Pruebas'),('politica','Política'),('integridad','Integridad')]:
        if needle in name:return title
    return {'.py':'Código Python sin ejecutar','.sql':'Esquema SQL','.md':'Documento técnico','.txt':'Texto','.csv':'Tabla','.json':'Evidencia estructurada'}.get(Path(path).suffix,'Otro')
def decode(data):
    try:return data.decode('utf-8-sig')
    except UnicodeError:return ''
def hazard(path):
    normal=path.replace('\\','/')
    return (not normal or normal.startswith('/') or ':' in normal or '..' in normal.split('/') or any(ord(c)<32 for c in normal) or any(s.endswith((' ','.')) for s in normal.rstrip('/').split('/')))
def zipreview(path):
    h=hashed[path]
    total=0
    try:
        with zipfile.ZipFile(ROOT/path) as z:
            lst=z.infolist()
            names=Counter(i.filename.replace('\\','/').casefold() for i in lst)
            for i in lst:
                n=i.filename.replace('\\','/')
                target=path+'!/'+n
                risk=hazard(n) or stat.S_ISLNK(i.external_attr>>16) or names[n.casefold()]>1
                r=dict(zip=path,sha256_zip=h,entradas=len(lst),entrada=n,bytes=i.file_size,comprimido=i.compress_size,sha256='',riesgo=risk,inspeccion='',manifiesto='manifest.json' if 'manifest.json' in z.namelist() else '',coincidencia_local='',coincidencia_manifiesto='',referencias='')
                archives.append(r)
                if risk or i.flag_bits&1 or sensitive(n):r['inspeccion']='Excluida por ruta, cifrado o sensibilidad'
                elif i.is_dir():r['inspeccion']='Directorio'
                elif len(lst)>2000 or i.file_size>16*1024**2 or total+i.file_size>128*1024**2 or i.file_size>300*max(1,i.compress_size):r['inspeccion']='Límite de inspección'
                else:
                    try:
                        with z.open(i) as stream:data=stream.read(16*1024**2+1)
                        if len(data)!=i.file_size:raise ValueError('size')
                        total+=len(data)
                        r['sha256']=digest(data)
                        r['inspeccion']='CRC y SHA-256 verificados'
                        local=(PurePosixPath(path).parent/n).as_posix()
                        r['coincidencia_local']=('IGUAL' if r['sha256']==hashed[local] else 'DIFERENTE') if local in hashed else 'NO_VERIFICABLE'
                        members[target]=data
                    except Exception as e:r['inspeccion']='INACCESIBLE '+type(e).__name__
                if target not in members:omit(target,'ZIP interno',r['inspeccion'])
    except (OSError,zipfile.BadZipFile) as e:omit(path,'Inspección ZIP',type(e).__name__)
for v in prior:
    if v['motivo']:omit(v['ruta'],'Contenido' if v['estado']!='HASH' else 'Documental y fuentes',v['motivo'])
for path in available:
    if path.lower().endswith('.zip'):zipreview(path)
def content(p):return members[p] if '!/' in p else (ROOT/p).read_bytes()
def addref(p,k,v,loc):
    refs.append(dict(origen=p,localizador=loc,tipo=k,referencia=v))
for path in sorted([*available,*members]):
    if path.endswith('.zip'):continue
    text=decode(content(path))
    if not text:continue
    texts[path]=text
    if path.endswith('.json'):
        try:objects[path]=json.loads(text)
        except ValueError:pass
    if path.endswith('/manifest.json') and isinstance(objects.get(path),dict):
        for k,h in objects[path].items():
            if not isinstance(h,str) or not re.fullmatch('[a-fA-F0-9]{64}',h):continue
            relative=k.replace('\\','/')
            if hazard(relative) or sensitive(relative):continue
            dst=path.rsplit('/',1)[0]+'/'+relative
            got=digest(members[dst]) if dst in members else hashed.get(dst)
            known[dst]='IGUAL' if got==h.lower() else 'DIFERENTE' if got else 'NO_VERIFICABLE'
            addref(path,'Manifiesto',relative+' '+known[dst],'clave '+relative)
for r in archives:
    path=r['zip']+'!/'+r['entrada']
    r['coincidencia_manifiesto']=known.get(path,'SIN ENTRADA PROPIA')
    if any(r[k]=='DIFERENTE' for k in ('coincidencia_local','coincidencia_manifiesto')):
        versions.append(dict(clase='ID-06 CONTRADICTORIO',nombre=path,variantes=2,fuentes=r['zip'],interpretacion='Verificar hashes sin seleccionar autoridad'))
idrx=re.compile(r'(?<![\w.-])(?:INV-\d{2}(?:\.\d+)?|MET-\d{2}\.\d+(?:-(?:EXP-\d+|[A-Z]\d*))?|REQ-\d{2}(?:\.\d+)?|SGC-\d+(?:\.\d+)?|HA-\d{2}|ADR-\d{2}|(?:CM|IC|AM|MUT)-M\d{2}|(?:FM|PS|MP)-\d{2}(?:\.\d+)?)(?![\w.-])',re.I)
files=re.compile(r'(?<![\w.-])(?:[\w.-]+/)*[\w.-]+\.(?:md|txt|csv|py|json|sql|zip)\b',re.I)
topics={'Decisión':r'\b(?:decisi[oó]n|autoriz[oó]|aclaraci[oó]n|aprobaci[oó]n|ADR-\d+)', 'Principios':r'\b(?:PD|PM|PS)-\d+|principios?', 'Contratos':r'contrato|can[oó]nic', 'Variables':r'\b(?:OFF|DIS|DEF|DCP|GK|TER|EXP)-\d{2}', 'Convenciones':r'cuantil|Q-LIN7|Q-EMP|Q-HF8|varianza|R90|denominador|convenci[oó]n', 'Fixtures':r'fixture|\bF[DM]-\d\d', 'Criterios':r'CA-[EDMS]\d+|criterios de aceptaci[oó]n','Hallazgos':r'HA-\d+|hallazgo','Resultados':r'\bPASS\b|\bFAIL\b|resultados|aprobadas','Restricciones':r'restricci[oó]n|restricciones|l[ií]mite|prohibici[oó]n|60 minutos', 'Dependencias':r'dependencia|biblioteca est[aá]ndar','Fuentes':r'\bFB-D\d+|https?://|bibliograf'}
topics={k:re.compile(v,re.I) for k,v in topics.items()}
def extract(path,t):
    deps=set();targets=set();first={};version=''
    if path.endswith('.py'):
        try:
            for node in ast.walk(ast.parse(t)):
                if isinstance(node,(ast.Import,ast.ImportFrom)):
                    for mod in ([node.module] if isinstance(node,ast.ImportFrom) else [n.name for n in node.names]):
                        if mod and not sensitive(mod):
                            deps.add(mod)
                            addref(path,'Importación estática',mod,'L'+str(node.lineno))
        except SyntaxError:addref(path,'Limitación','Análisis sintáctico incompleto','archivo')
    obj=objects.get(path)
    if isinstance(obj,dict):
        for k in ['version','versión','version_protocolo']:
            if re.fullmatch(r'v?\d+(\.\d+){1,3}',str(obj.get(k,''))):version=str(obj[k])+' (campo '+k+')'
    if isinstance(obj,list) and obj and isinstance(obj[0],dict) and 'version' in obj[0]:
        values={str(v.get('version')) for v in obj if isinstance(v,dict)}
        if all(re.fullmatch(r'v?\d+(\.\d+){1,3}',v) for v in values):version=', '.join(sorted(values))+' (registros)'
    for i,line in enumerate(t.splitlines(),1):
        if i==1 and path.endswith('.md'):
            v=re.search(r' v(\d+\.\d+\.\d+)',line)
            if v:version=v.group(1)+' (título)'
        if not line:continue
        for k,rx in topics.items():
            if k not in first and rx.search(line):first[k]=i
        if path.endswith(('antes.json','despues.json','antes.csv','despues.csv','manifest.json')):continue
        for rx,typ in ((idrx,'Identificador'),(files,'Archivo citado')):
            for match in rx.finditer(line):
                v=match.group()
                if len(v)>150 or v in targets or sensitive(v) or v.startswith('..'):continue
                targets.add(v)
                addref(path,typ,v,'L'+str(i))
        if path.endswith('.md'):
            for domain in re.findall(r'https?://([a-zA-Z0-9.-]+)',line):
                if domain not in targets:
                    targets.add(domain)
                    addref(path,'Dominio bibliográfico sin consulta',domain,'L'+str(i))
    for k,line in first.items():addref(path,'Primera mención temática',k,'L'+str(line))
    return '; '.join(sorted(deps)), '; '.join(sorted(targets)),version
def exportreason(path,data):
    if '!/' in path:return 'Entrada histórica con copia local registrada. No duplicar rutas del ZIP'
    if path.endswith('.zip'):return 'Contenedor histórico documentado por entrada'
    if '/evidencias/' in path:return 'Intermedio o copia de ejecución. Priorizar fuentes del estudio'
    if path.startswith(('src/','tests/')):return 'Código de operación o conexión sin transferencia'
    if path.startswith('research/') and (path.endswith(('.py','.sql')) or '/fixtures/' in path):return 'Componente técnico de simulación o transporte, fuera de la selección de fuentes textuales'
    if Path(path).name in ('antes.csv','despues.csv','antes.json','despues.json','carpeta_restringida.json'):return 'Inventario histórico de rutas internas, solo referencia'
    if Path(path).suffix not in ('.md','.json','.csv','.py','.txt','.sql'):return 'Formato no seleccionado'
    if not data:return 'Texto no decodificable o vacío'
    if re.search(r'(?i)(?:bearer\s+[a-z0-9_.-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|(?:client_secret|password|access_token|refresh_token|api_key|authorization)["\x27 ]*[:=]\s*["\x27]?[a-z0-9._+/=-]{6,}|https?://[^/\s]+:[^/\s]+@|[?&](?:key|token|signature|code)=.{5,})',data):return 'Patrón de acceso potencial. Omitido preventivamente'
    return ''


def createzip(path,pairs):
    with zipfile.ZipFile(OUT/path,'x',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for k,data in sorted(pairs):
            assert not hazard(k) and not sensitive(k)
            info=zipfile.ZipInfo(k,(2000,1,1,0,0,0))
            z.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
def summary(name):
    with zipfile.ZipFile(OUT/name) as z:
        assert z.testzip() is None
        return dict(ruta=str(OUT/name),archivos=len(z.namelist()),bytes=(OUT/name).stat().st_size,sha256=filehash(OUT/name))
for index,path in enumerate(sorted([*available,*members]),1):
    txt=texts.get(path,'')
    deps,links,version=extract(path,txt)
    why=exportreason(path,txt)
    if why:omit(path,'ZIP de fuentes',why)
    else:sources[path]=content(path)
    name=Path(path).name
    inner='!/' in path
    st=pending
    status=ap
    ev='Sin constancia de aprobación metodológica individual'
    lim='Hash de archivo o manifiesto acredita identidad de bytes. Autoría y completitud pendientes'
    if known.get(path)=='DIFERENTE':st='ID-06 CONTRADICTORIO'
    if path.endswith(('plan_INV-06.md','decisiones_arquitectonicas.md','arquitectura_propuesta.md','informe_arquitectonico.md')):
        status='AP-01 PROPUESTA';ev='Propuesta o diseño candidato documentado'
    if path.endswith('aclaracion.md'):
        ev='Autorización reportada en L2 para dos referencias de FD-01. Sin acta independiente de etapa'
    if path.endswith('/informe_tecnico.md'):ev='Informe técnico. El resultado del ensayo no acredita aceptación de etapa'
    if name.startswith(('preliminar','bloqueado_','inicial_','forma_')):lim='Etapa previa preservada. No se asigna vigencia'
    if inner:lim+='; copia en contenedor'
    h=digest(members[path]) if inner else hashed[path]
    docs.append(dict(id=f'DOC-{index:04}',ruta=path,nombre=name,extension=Path(name).suffix,bytes=len(members[path]) if inner else available[path]['bytes'],sha256=h,investigacion=research(path),version=version or 'NO IDENTIFICADA',tipo=kind(path),dependencias=deps,referencias=links,integridad_documental=st,contraste=known.get(path,'Sin entrada verificable en manifiesto'),aprobacion=status,evidencia=ev,limitaciones=lim,fuentes_zip='OMITIDO' if why else 'INCLUIDO'))
    if inner:continue
    if name=='decisiones_arquitectonicas.md':
        for i,line in enumerate(txt.splitlines(),1):
            if line.startswith('## ADR-'):adr=line[3:];start=i
            if line.startswith('| Decisión propuesta |'):
                decisions.append(dict(id=adr.split()[0],asunto=adr,decision=line.split('|')[2].strip(),ruta=path,lineas=f'{start}-{i}',estado=status))
    if name=='aclaracion.md':
        decisions.append(dict(id='FD-01',asunto='Asimetría y exceso de curtosis',decision='Autorización reportada de las dos correcciones. Referencias anteriores conservadas',ruta=path,lineas='2',estado=ap))
    if name=='hallazgos.csv':
        for i,r in enumerate(csv.DictReader(io.StringIO(txt)),2):
            findings.append(dict(id=r['id'],ruta=path,linea=i,antecedente=r.get('antecedente',r.get('antecedente_reportado')),tratamiento=r.get('tratamiento',r.get('control_local')),estado_reportado=r['estado']))
for r in archives:
    dst=r['zip']+'!/'+r['entrada']
    r['referencias']=next((v['id'] for v in docs if v['ruta']==dst),'')
createzip(SRC,sources.items())
table('inventario_paquetes_zip.csv',archives)
table('inventario_documental.csv',docs)
table('referencias_documentales.csv',refs)
table('decisiones_localizadas.csv',decisions)
table('hallazgos_localizados.csv',findings)
table('exclusiones.csv',omitted)
docmap={v['ruta']:v['id'] for v in docs}
table('inventario_archivos.csv',[v|dict(documento=docmap.get(v['ruta'],'')) for v in prior if v['estado'] in ('HASH','SIN_ACCESO_CONTENIDO')])
groups=defaultdict(list);names=defaultdict(list)
for k,v in hashed.items():groups[v].append(k)
for k,data in members.items():groups[digest(data)].append(k)
for v in docs:names[v['nombre'].casefold()].append(v)
dups=[]
for h,paths in sorted(groups.items()):
    if len(paths)<2:continue
    for path in paths:
        dups.append(dict(sha256=h,miembros=len(paths),ruta=path,clase='Copia interna' if '!/' in path else 'Archivo local',documento=docmap.get(path,'')))
table('duplicados_exactos.csv',dups)
for k,group in names.items():
    vals={v['sha256'] for v in group}
    if len(vals)>1:
        versions.append(dict(clase='HOMÓNIMO',nombre=k,variantes=len(vals),fuentes=' '.join(v['id'] for v in group),interpretacion='Contenido diferente. Relación y autoridad sin verificar'))
for k,source,expl in [
 ('FD-01','methodology/MET-01.3/aclaracion.md L2 y referencias.json','Versiones relacionadas. Correcciones declaradas y preservación de referencias históricas'),
 ('Inventario descriptivo','methodology/MET-01.3-EXP-02/informe_tecnico.md L10','42 procedimientos agrupados frente a 82 elementos. Diferencia de alcance declarada'),
 ('PT-D58','methodology/MET-01.3-EXP-02/contraste_generador.json y preliminar.json','Cambio de clasificación de heterogeneidad con grupos ausentes. Revisión reportada'),
 ('HA-07 a HA-10','methodology/MET-01.3/hallazgos.csv y methodology/MET-01.3-EXP-02/hallazgos.csv','Seguimiento de mitigaciones en capas distintas. No implica cierre')]:
    versions.append(dict(clase='RELACIÓN EXPLÍCITA',nombre=k,variantes='Ver fuentes',fuentes=source,interpretacion=expl))
table('conflictos_versiones.csv',versions)
print('documentos',len(docs),'fuentes',len(sources),'refs',len(refs),'archivos ZIP',len(archives),Counter(v['coincidencia_manifiesto'] for v in archives),'decisiones',len(decisions),'hallazgos',len(findings))
print('referencias',Counter(r['referencia'] for r in refs if r['tipo']=='Identificador' and r['referencia'].startswith(('INV','MET','REQ','PS','MP','CM-','IC-','AM-','FM-'))))
print('omitidos por patrón',[v['ruta'] for v in omitted if v['motivo'].startswith('Patrón')])


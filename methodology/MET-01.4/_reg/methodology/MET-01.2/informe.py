from registro import *
import platform
def leer(p):
    return json.loads(Path(p).read_text(encoding='utf8'))
def invent(p):
    with open(p+'.csv',encoding='utf-8-sig') as f:
        return {x['ruta']:x['sha256'] for x in csv.DictReader(f)}
a,b=[leer(i+'/contenido.json') for i in 'AB']
ma,mb=[leer(i+'/meta.json') for i in 'AB']
pre,post=map(invent,['antes','despues'])
diff=sorted(k for k in pre.keys()|post.keys() if pre.get(k)!=post.get(k))
cat=a['catalogo']
guardar('catalogo_variables.json',cat)
tabla('catalogo_variables.csv',cat)
guardar('metricas_derivadas.json',a['metricas'])
casos=a['casos'].copy()
for n,e,o in [('PID distinto',True,ma['pid']!=mb['pid']),('contenido',True,a==b),('SHA-256',hash_obj(a),hash_obj(b))]:
    casos.append(dict(prueba='PT-M20',subcaso=n,variables='todos',regla='',entrada='A y B',esperado=e,obtenido=o,
        resultado='PASS' if e==o else 'FAIL',estado='VALID' if e==o else 'INVALID',modalidad='reproducción',unidad='control',version='1.0',fuente='procesos locales',periodo='REG'))
grupos=[f'PT-M{i:02}' for i in range(1,21)]+[f'EX-M{i:02}' for i in range(1,7)]
pm=[dict(id=f'PM-{i:02}',principio=n,pruebas=' '.join(map(pt,s.split()))) for i,(n,s) in enumerate(principios,1)]
tabla('principios_matematicos.csv',pm)
rr=[]
for i,(n,_) in enumerate(reglas,1):
    k=f'RIM-{i:02}'
    rr.append(dict(id=k,nivel='RI-1' if i<=5 else 'RI-2' if i<=13 else 'RI-3',regla=n,
        variables=' '.join(c['id'] for c in cat if k in c['integridad']),
        pruebas=' '.join(sorted({r['prueba'] for r in casos if r['regla']==k}))))
tabla('reglas_integridad.csv',rr)
tabla('matriz_pruebas.csv',casos)
traza=[]
for r in casos:
    ids=cat if r['variables']=='todos' else [c for c in cat if c['id'] in r['variables'].split()]
    traza.append(dict(variables=' '.join(c['id'] for c in ids),principios=' '.join(p['id'] for p in pm if r['prueba'] in p['pruebas'].split()),
                      regla_ejecutada=r['regla'] or 'sin control RIM específico',reglas_del_contrato=' '.join(sorted({k for c in ids for k in c['integridad'] if k.startswith('RIM')})),
                      prueba=r['prueba'],subcaso=r['subcaso'],resultado=r['resultado']))
tabla('matriz_trazabilidad.csv',traza)
res={}
for g in grupos:
    vals=[r['resultado'] for r in casos if r['prueba']==g]
    res[g]=dict(estado=next((s for s in ['FAIL','BLOCKED','NOT_RUN','PASS'] if s in vals),'NOT_RUN'),total=len(vals),aprobados=vals.count('PASS'))
def pasa(*gs):
    return all(res[g]['estado']=='PASS' for g in gs)
n_ok=sum(r['resultado']=='PASS' for r in casos)
controles=[
 pasa(*grupos[:20]),pasa(*grupos[20:]),all(x['total'] for x in res.values()) and len(a['casos'])==len(b['casos']),
 len(cat)==64 and pasa('PT-M19'),len(pm)==20 and all(set(x['pruebas'].split())<=set(grupos) for x in pm),
 len(rr)==15 and all('PT-M18' in x['pruebas'] for x in rr) and pasa('PT-M18'),
 pasa('PT-M04','PT-M05','EX-M03'),pasa('PT-M17'),n_ok==len(casos),pasa('PT-M20'),
 leer('revision_local.json')=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('*.py')},not diff and len(pre)==6973,pasa('EX-M06') and res['EX-M06']['total']==5,
 all(Path(p).is_file() for p in ['protocolo.md','criterios_aceptacion.md','fundamento_teorico.md','fuentes.md','verificar.py','matriz_trazabilidad.csv'])]
bases=['20 principales','6 complementarios','Revisión del guion §§12–13 y matriz por caso','PT-M19 y catálogo','principios_matematicos.csv','PT-M18 y reglas_integridad.csv','PT-M04, M05 y EX-M03','PT-M17, contenido y huella','Comparaciones exactas','PT-M20 y A/B','Revisión manual de código y comandos locales, sin telemetría de red','antes.csv y despues.csv','EX-M06','Inventario y verificador']
ca={f'CA-E{i:02}':dict(estado='PASS' if ok else 'FAIL',base=s) for i,(ok,s) in enumerate(zip(controles,bases),1)}
guardar('resultados.json',dict(grupos=res,criterios=ca,subcasos=casos,protegidos=len(pre),diferencias=diff,sha256=[hash_obj(a),hash_obj(b)]))
root=Path.cwd()
archivos=sorted(p for p in root.rglob('*') if p.is_file() and '.venv' not in p.parts and p.name not in ('informe_tecnico.md','manifest.json'))
def lineas(xs):
    return chr(10).join(xs)
tg=lineas(f"| {g} | {r['estado']} | {r['aprobados']}/{r['total']} |" for g,r in res.items())
tc=lineas(f"| {k} | {r['estado']} | {r['base']} |" for k,r in ca.items())
mut=lineas(f"- {r['subcaso']} · {r['resultado']} · valor mutado {r['entrada']['mutante']}" for r in casos if r['prueba']=='EX-M06')
lista=lineas(f'- `{p}`' for p in archivos+[root/'informe_tecnico.md',root/'manifest.json'])
rec='Recomiendo aprobar el alcance sintético sujeto a revisión del usuario.' if all(controles) else 'Recomiendo investigar las discrepancias antes de aprobar.'

informe=f"""# MET-01.2-EXP-01 · Informe técnico

## Resumen
Se registraron {len(cat)} contratos iniciales. De {len(casos)} comparaciones distintas, {n_ok} coinciden con la expectativa. Las réplicas no duplican el recuento. {rec}

## Entorno y arquitectura
{platform.system()} {platform.release()}, {platform.machine()}. Python {ma['python']}. Se autorizó crear `{ma['entorno']}` sin pip al faltar el entorno anterior y la ruta de pc. Solo biblioteca estándar. El lanzador inicia dos intérpretes aislados sin escritura de bytecode. El gancho de auditoría de los procesos experimentales rechaza sockets, procesos auxiliares y comandos del sistema. CA-E11 se basa en inspección de acciones y código. No se instalaron paquetes ni se ejecutó el cliente MCP. No hubo consultas externas, autenticación, commits ni cambios globales.

registro.py construye las definiciones y motor.py implementa las operaciones. fixtures.py y los casos literales en pruebas.py fijan las entradas y oráculos. Los resultados agrupados se leen como numerador, denominador y valor. Las medias conservan los totales y los pares de entrada. Las fracciones se serializan en forma reducida. matriz_pruebas.csv y resultados.json comparan esperado y obtenido por subcaso. matriz_trazabilidad.csv distingue reglas del contrato de las evaluadas en cada caso. PASS puede corresponder al rechazo esperado de un dato inválido.

## Pruebas y controles
| Grupo | Estado | Coincidencias |
|---|---|---|
{tg}

## Criterios
| ID | Estado | Evidencia |
|---|---|---|
{tc}

## Reproducción y mutaciones
PID {ma['pid']} y {mb['pid']}. Los metadatos volátiles se guardan en A/meta.json y B/meta.json. El contenido canónico usa JSON UTF-8 ordenado sin espacios.
- A `{hash_obj(a)}`
- B `{hash_obj(b)}`

Cada mutante se ejecutó en un módulo transitorio con control de referencia.
{mut}

## Protección y limitaciones
{len(pre)} archivos iniciales, {len(post)} finales, {len(diff)} diferencias de ruta o SHA-256. Los inventarios incluyen .git y excluyen exclusivamente el árbol experimental nuevo. manifest.json cubre los entregables salvo el entorno y el propio manifiesto.

Los resultados solo cubren los fixtures. No acreditan validez empírica, capacidad predictiva, preparación para producción, disponibilidad de datos ni equivalencia con Betano Colombia, StatsHub u Opta. La elegibilidad real y las fórmulas de posesión y atajadas quedan pendientes. La reconstrucción temporal supone mitades certificadas completas. La prueba de relevos presupone cobertura declarada y no infiere vínculos ausentes. La aprobación definitiva corresponde al usuario.

## Repetición y verificación independiente en PowerShell
La repetición comprueba la línea base y reemplaza las evidencias generadas. El segundo comando de Python permite verificar sin regenerar.

```powershell
Set-Location -LiteralPath '{root}'
& .\\.venv\\Scripts\\python.exe -I -B repetir.py
& .\\.venv\\Scripts\\python.exe -I -B aislado.py verificar.py
```

## Rutas
{lista}
"""
Path('informe_tecnico.md').write_text(informe,encoding='utf8')
guardar('manifest.json',{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in archivos+[root/'informe_tecnico.md']})
print(len(casos),n_ok,len(diff),rec)


from pathlib import Path
import json, hashlib, csv

def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(',', ':'))

def hash_obj(x):
    return hashlib.sha256(canon(x).encode()).hexdigest()

def guardar(nombre, x):
    Path(nombre).write_text(json.dumps(x, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf8')

def tabla(nombre, filas):
    with open(nombre, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        for r in filas:
            w.writerow({k:canon(v) if isinstance(v,(list,dict)) else v for k,v in r.items()})

dominios = {
 'conteo': ('entero >= 0','eventos','suma disjunta','discreto no negativo'),
 'modelo': ('real finito >= 0','eventos esperados','bloqueada sin modelo común','continuo no negativo'),
 'proporción': ('real finito [0,1]','fracción','recomponer componentes compatibles','acotado'),
 'duración': ('real finito >= 0','minutos','suma de intervalos disjuntos del participante','continuo no negativo'),
 'binaria': ('entero 0 o 1','indicador','sin suma','binario'),
 'categoría': ('texto no vacío','etiqueta','sin suma','nominal'),
 'instante': ('periodo, reloj y tiempo no negativo','minuto de reloj declarado','sin suma','temporal')}
tipos = dict.fromkeys(['OFF-11','OFF-12'],'modelo') | dict.fromkeys(['DIS-04','DIS-07','GK-06'],'proporción')
tipos.update({'EXP-%02d'%i:t for i,t in enumerate('duración binaria binaria categoría categoría instante instante binaria binaria binaria'.split(),1)})
reglas = [
 ('Conteo natural','conteo'),('Fracción unitaria','proporción'),('Exposición no negativa','EXP-01'),
 ('Tasa con exposición positiva','conteo EXP-01'),('Denominador positivo','proporción'),
 ('A puerta ≤ total','OFF-01 OFF-02'),('Completados ≤ intentados','DIS-01 DIS-02 DIS-03 DIS-04'),
 ('Ganados ≤ disputados','DEF-07 DEF-08 DEF-09 DEF-10'),
 ('Partición exclusiva y exhaustiva','OFF-01 OFF-02 OFF-03 OFF-04'),
 ('Periodos completos disjuntos','conteo'),('Perspectivas opuestas','conteo'),
 ('Cobertura individual completa','conteo'),('Secuencia de relevos','EXP-06 EXP-07 EXP-08 EXP-09'),
 ('Enfrentados respecto de concedidos y atajadas','GK-01 GK-02 GK-03'),
 ('Faltas de perspectivas opuestas','DCP-01 DCP-02')]
principios = [
 ('Identidad','19'),('Dominio','01 02 03 19'),('Unidad de análisis','13 X04'),('Periodo','11 12'),
 ('Absoluto e intensidad','03 09'),('Exposición conservada','04 10 X01 X02'),('Componentes conservados','04 07 08 16 X01 X02'),
 ('No sumar no aditivas','08 16 X05'),('Original y derivado','17 X05'),('Relevos separados','14 15'),
 ('Cero y desconocido','05 X03'),('Identidades condicionadas','06 07 18'),('Sin equivalencia comercial','19'),
 ('Correspondencia versionada sin proveedor real','19'),('Estimación separada','19'),
 ('Soportes candidatos sin selección','19'),('Reproducción','20 X06'),('Sin equivalencia textual','19'),
 ('Contexto temporal','11 12 15'),('Incompatibilidad explícita','15 X04 X05')]
def pt(s):
    return 'EX-M'+s[1:] if s.startswith('X') else 'PT-M'+s

def catalogo():
    for linea in Path('nombres.txt').read_text(encoding='utf-8-sig').splitlines():
        pref,fam,*nombres=linea.split('|')
        for i,n in enumerate(nombres,1):
            k=f'{pref}-{i:02}'
            t=tipos.get(k,'conteo')
            d,u,a,m=dominios[t]
            obs=['jugador-encuentro'] if pref=='EXP' else ['equipo-encuentro','jugador-encuentro']
            if t=='conteo':
                obs.append('encuentro')
            if pref=='DCP':
                obs.append('árbitro-encuentro')
            if k in ('DIS-07','TER-02'):
                obs=['equipo-encuentro']
            rr=[f'RIM-{j:02}' for j,(_,ids) in enumerate(reglas,1) if {k,t}.intersection(ids.split())]
            rel=sorted({v for j,(_,ids) in enumerate(reglas,1) if f'RIM-{j:02}' in rr for v in ids.split() if '-' in v and v!=k})
            den={'DIS-04':'DIS-02 / DIS-01','DIS-07':'BLOCKED: base de posesión sin definir','GK-06':'BLOCKED: elegibilidad sin definir'}.get(k,'no aplica')
            yield dict(id=k,tecnico=k.lower().replace('-','_'),nombre=n,version='1.0',familia=fam,
                naturaleza=t,dominio=d,unidad=u,observacion=obs,periodos=['H1+añadido','H2+añadido','REG'],
                exposicion='EXP-01 para intensidad individual' if t=='conteo' and 'jugador-encuentro' in obs else 'no aplica',
                componentes=den,agregacion=a+' con igual definición, unidad y modalidad',
                origen='estimación' if t=='modelo' else 'original',
                derivadas={'conteo':['absoluta','tasa con exposición compatible','acumulada disjunta'],
                           'proporción':['media','razón agrupada con componentes']}.get(t,[]),
                relaciones=rel,integridad=['dominio','contexto']+rr,soporte_candidato=m,
                fuente='MET-01.2-C §4, compatibilidad sintética',homologacion='UNVERIFIED',
                version_mapa='1.0',comercial='UNVERIFIED')

def registrar(indice,r):
    key=r['id'],r['version']
    if key in indice:
        return 'INVALID'
    indice[key]=r.copy()
    return 'VALID'

def homologar(r,nombre,mapa=None):
    if not mapa or not all(mapa.get(x) for x in ('proveedor','version','evidencia')):
        return 'UNVERIFIED'
    return 'VALID' if (mapa.get('id'),mapa.get('definicion'),mapa.get('campo'),mapa['version']) == (r['id'],r['version'],nombre,r['version_mapa']) else 'INCOMPATIBLE'

metricas=[dict(id=k,version='1.0',numerador='OFF-02',denominador=d,unidad='fracción',modalidad='derivada',
               fuente='MET-01.2-C §9',homologacion='UNVERIFIED')
          for k,d in [('SOT_INTERNA','OFF-01'),('SOT_REF_OPTA','OFF-01 menos OFF-04 y solo autogoles incluidos, disjuntos de bloqueados')]]



from util import *
from functools import lru_cache
contracts={r['id']:r for r in load('variables.json')}
titles=[
'solicitadas|disponibles|elegibles|válidas|ceros confirmados|nulas|ausentes|inválidas|no aplicables|indicadores de cobertura',
'media|mediana|modas|media ponderada|recortada|winsorizada',
'mínimo|máximo|rango|varianza descriptiva|varianza muestral|desviación descriptiva|desviación muestral|CV|IQR|MAD|índice de dispersión',
'frecuencias absolutas|frecuencias relativas|masa empírica|distribución acumulada|cuantiles|soporte observado',
'asimetría|curtosis y exceso|frecuencia de ceros|concentración baja|concentración alta|número de modas|media menos mediana',
'superior|inferior|igual|superior o igual|inferior o igual|múltiples líneas|secuencias consecutivas',
'exposición acumulada|exposición media|exposición mediana|dispersión de exposición|producción acumulada|producción media|R90 acumulado|media simple R90|distribución de intensidades|estratificación',
'serie cronológica|media móvil|mediana móvil|dispersión móvil|media acumulada|comparación de ventanas|pendiente|autocorrelación|diagnóstico preliminar de cambio|secuencias temporales',
'Tukey|Z|Z modificada|sensibilidad|clasificación contextual',
'cobertura|concentración|dispersión|forma|ceros|exposición|estabilidad|dependencia|sensibilidad|heterogeneidad']
def code(g,j): return f'ED-{g:02}.{j:02}' if g<10 else f'DG-{j:02}'
items={code(g,j):(g,j,n) for g,row in enumerate(titles,1) for j,n in enumerate(row.split('|'),1)}
coverage=set(list(items)[:10])
core=coverage|{code(g,j) for g,js in [(2,[1,2,3]),(3,[1,2,3,4,5,7,9,10]),(4,[1,2,3,4,5,6])] for j in js}
deps={'DG-01':['01.10'],'DG-02':['05.04','05.05'],'DG-03':['03.05'],'DG-04':['05.07'],'DG-05':['05.03'],'DG-06':['07.07'],'DG-07':['08.06'],'DG-08':['08.08'],'DG-09':['09.04'],'DG-10':['02.01'],'ED-09.05':['09.01'],'ED-08.09':['08.06'],'ED-03.08':['02.01','03.07'],'ED-03.11':['02.01','03.05'],'ED-05.06':['02.03'],'ED-05.07':['02.01','02.02'],'ED-09.01':['03.09']}
def selection(mode,custom=()):
    if mode=='FULL': return set(items)
    if mode=='CORE': return core.copy()
    if mode!='CUSTOM' or not set(custom)<=items.keys():return None
    result=set(custom)|coverage
    pending=list(result)
    while pending:
        for k in deps.get(pending.pop(),[]):
            key='ED-'+k
            if key not in result:
                pending.append(key)
                result.add(key)
    return result
requirements=[
'marco explícito|registro recibido|disponible aplicable|estado OBSERVED o ZERO|estado ZERO|estado NULL|marco o ABSENT|estado INVALID|estado NOT_APPLICABLE|marco y denominadores positivos',
'n≥1|orden numérico|soporte no vacío|pesos finitos ≥0 y suma positiva|0≤alfa<0.5|0≤alfa<0.5',
'orden|orden|diferencia en escala|n≥1|n≥2|n≥1|n≥2|escala de razón, media positiva|Q-LIN7|mediana convencional|conteo con media positiva y n≥2',
'soporte|n válido|valores puntuales|orden|p entre 0 y 1, método identificado|valores comparables',
'm2 positivo, ajuste n≥3|m2 positivo, ajuste n≥4|cero interpretable|límites bajos explícitos|límites altos explícitos|empates incluidos|orden y media',
'umbral >|umbral <|umbral =|umbral ≥|umbral ≤|líneas finitas|línea e índice preservado',
'minutos conocidos|minutos conocidos|orden de minutos|minutos n≥2 para s²|eventos aditivos|eventos compatibles|minutos positivos|minutos positivos|tasas individuales|estratos disjuntos y exhaustivos',
'eje y unidad|ancho positivo|ancho positivo|ancho ≥2 para s²|prefijos válidos|dos intervalos explícitos|tiempos finitos crecientes|eje uniforme y 0≤k<n|ventanas comparables|umbral e índice',
'Q-LIN7 y factor 1.5|s positivo|MAD positivo|alfa y exclusión identificada|evidencia para documentar contexto',
'marco|dos regiones|n≥2|media y mediana|ceros válidos|minutos positivos|ventanas|retardo|alternativas|dos grupos identificados']
N='NOT_APPLICABLE'
U='UNVERIFIED'
@lru_cache(None)
def rule(k,key):
    c=contracts[k]
    t=c['naturaleza']
    g,j,title=items[key]
    cond=requirements[g-1].split('|')[j-1]
    state='APPLICABLE'
    why='Admite '+title+' en '+t
    if g==1 or key=='DG-01':
        if j==5 and t in ('categoría','instante'): state,why=N,'Sin cero numérico semántico'
        elif j in (1,7,10) or g==10: state,why='CONDITIONAL','Depende del marco declarado'
    elif key=='ED-03.11' and t!='conteo':state,why=N,'La razón varianza/media se limita a conteos'
    elif g==7 or key=='DG-06':
        if t!='conteo':state,why=N,'La producción de este bloque exige eventos aditivos'
        elif 'jugador-encuentro' not in c['observacion'] and j not in (5,6): state,why=N,'Contrato sin exposición individual'
        else:state,why='CONDITIONAL','Producción homogénea o participación individual en minutos'
    elif t=='instante':state,why=U,'Requiere normalizar periodo y reloj antes de comparar instantes'
    elif t=='categoría' and key not in ('ED-02.03','ED-04.01','ED-04.02','ED-04.03','ED-04.06','ED-05.06','ED-08.01'):
        state,why=N,'Etiqueta nominal sin orden ni distancia aritmética'
    elif t=='binaria' and key=='ED-03.08':state,why=N,'CV no interpretado para indicadores'
    elif g in (5,6,8,9,10) or key in ('ED-02.04','ED-02.05','ED-02.06','ED-03.08','ED-03.11','ED-04.05') or t=='modelo':
        state='CONDITIONAL'
        if t=='modelo':cond+=' y misma versión del modelo'
    return state,why,cond
def matrix():
    return [dict(variable=k,elemento=p,dominio=c['naturaleza'],regla=p+' / '+c['naturaleza'],estado=r,justificacion=why,condiciones=cond) for k,c in contracts.items() for p in items for r,why,cond in [rule(k,p)]]
def complete(keys):return set(keys)==set(items) and len(keys)==82


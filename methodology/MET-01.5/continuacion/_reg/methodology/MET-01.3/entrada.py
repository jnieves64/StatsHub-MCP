from base import OLD,read
from estadistica import *
from datetime import date,timedelta
cat={r['id']:r for r in read(OLD/'catalogo_variables.json')}
states=['OBSERVED','ZERO','NULL','ABSENT',NA,BAD]
def applicable(k):
    if k not in cat: return BAD
    t=cat[k]['naturaleza']
    groups=[1,4,10]
    if t not in ('categoría','instante'): groups.extend([2,3,5,6,8,9])
    if t=='categoría': groups.append(2)
    if t=='conteo': groups.append(7)
    return sorted(groups)
def observation(i,x,k='OFF-01',**kw):
    return dict(entidad='J',encuentro=str(i),id=k,version='1.0',unidad='jugador-encuentro',
        periodo='REG',modalidad='original',valor=x,estado='ZERO' if x==0 else 'OBSERVED',
        minutos=90,fecha=(date(2020,1,1)+timedelta(days=i)).isoformat(),indice=i,
        fuente='sintética',revision='1')|kw
def domain(t,x):
    if t=='conteo': return type(x) is int and x>=0
    if t=='binaria': return type(x) is int and x in (0,1)
    if t=='categoría': return type(x) is str and bool(x.strip())
    if t=='instante': return isinstance(x,dict) and x.get('periodo') in ('H1','H2') and x.get('reloj') in ('local','absoluto') and domain('duración',x.get('minuto'))
    return num(x) and x>=0 and (t!='proporción' or x<=1)
def validate(rows):
    seen=set()
    context=None
    values=[]
    for r in rows:
        k=r.get('id')
        if k not in cat: return BAD
        c=cat[k]
        if not all(r.get(v) for v in ('entidad','encuentro','fuente','revision','fecha')): return BAD
        if type(r.get('indice')) is not int: return BAD
        try: date.fromisoformat(r['fecha'])
        except (ValueError,TypeError): return BAD
        if r.get('version')!=c['version'] or r.get('unidad') not in c['observacion'] or r.get('periodo') not in c['periodos']: return BAD
        if r.get('modalidad') not in ('original','ajustada'): return BAD
        ctx=tuple(r[v] for v in ('entidad','id','version','unidad','periodo','modalidad','fuente','revision'))
        if context and context!=ctx: return BAD
        context=ctx
        key=ctx+(r['encuentro'],)
        if key in seen: return BAD
        seen.add(key)
        if r.get('minutos') is not None and not domain('duración',r['minutos']): return BAD
        s=r.get('estado')
        if s not in states: return BAD
        x=r.get('valor')
        if s=='ABSENT' and x is not None: return BAD
        if s=='ABSENT': continue
        if s in ('NULL',NA,BAD):
            if s!=BAD and x is not None: return BAD
            continue
        if not domain(c['naturaleza'],x) or (s=='ZERO')!=(x==0): return BAD
        values.append(x)
    return values
def coverage(rows):
    values=validate(rows)
    if values==BAD: return BAD
    count=Counter(r['estado'] for r in rows)
    n=len(rows)
    d=n-count['ABSENT']
    e=d-count[NA]
    v=len(values)
    return [n,d,e,v,F(d,n) if n else NA,F(v,e) if e else NA,F(v,n) if n else NA,[count[s] for s in states]]



def inspect_rows(rows):
    """Inspección previa con causa y posiciones conservadas, sin deduplicar."""
    result=validate(rows)
    causes=[]
    seen={}
    for i,r in enumerate(rows):
        if r.get('id') not in cat: causes.append([i,'IDENTIFICADOR_DESCONOCIDO'])
        if not r.get('entidad') or not r.get('encuentro'): causes.append([i,'IDENTIDAD_INCOMPLETA'])
        key=(r.get('entidad'),r.get('encuentro'),r.get('id'),r.get('unidad'))
        if key in seen:
            old=seen[key]
            if old.get('periodo')==r.get('periodo'): causes.append([i,'DUPLICADO'])
            elif 'REG' in (old.get('periodo'),r.get('periodo')): causes.append([i,'SOLAPAMIENTO'])
        seen[key]=r
        if any(r.get(k)!=rows[0].get(k) for k in ('version','revision')): causes.append([i,'VERSION_CONTRADICTORIA'])
        if r.get('modalidad')!=rows[0].get('modalidad'): causes.append([i,'MODALIDAD_INCOMPATIBLE'])
    if result==BAD and not causes: causes.append([None,'CONTRATO_INVALIDO'])
    return dict(estado=BAD if causes else 'DESCRIPTIVE',causas=causes,originales=rows)
def profile(rows,axis='aparición'):
    report=inspect_rows(rows)
    if report['causas'] or not rows: return report
    k=rows[0]['id']
    kind=cat[k]['naturaleza']
    x=validate(rows)
    report['cobertura']=coverage(rows)
    report['version']='1.0.0'
    if not x:
        report['estado']=INC
        return report
    if kind=='instante':
        report['frecuencia_periodo']=freq([v['periodo'] for v in x])
        return report
    report.update(moda=modes(x),frecuencias=freq(x))
    if kind=='categoría': return report
    report.update(media=avg(x),mediana=med(x),varianza=var(x),mad=mad(x),extremos=extremes(x))
    valid=[r for r in rows if r['estado'] in ('ZERO','OBSERVED')]
    t=[r['indice'] if axis=='aparición' else date.fromisoformat(r['fecha']).toordinal() for r in valid]
    report.update(eje=axis,pendiente=temporal(x,t,axis=axis),ventana=rolling(x,t,3,axis=axis))
    if kind=='conteo':
        report.update(dispersion=dispersion(x),p50=quant(x,F(1,2)))
        if rows[0]['unidad']=='jugador-encuentro':
            pairs=[(r['valor'],r.get('minutos')) for r in valid]
            rate=exposure(pairs)
            report.update(pares=pairs,intensidades=rate,causa_exposicion={UN:'EXPOSICION_NULA_AMBIGUA',INC:'EXPOSICION_INCOMPLETA'}.get(rate) if isinstance(rate,str) else None)
    return report

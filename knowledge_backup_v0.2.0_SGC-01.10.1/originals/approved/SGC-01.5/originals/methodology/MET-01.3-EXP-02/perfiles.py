from catalogo import *
from marco import validate,obs,C
from operaciones import calculate
import nucleo as s
from nucleo import BAD,INC,UN,NA
V='VALID'
NR='NOT_REQUESTED'
version='1.0.0'
def options(n):
    return dict(pesos=[1]*n,alfa=0.1,baja=[0,1],alta=[3,9],lineas=[0,1.5,2],cuantiles=[['Q-EMP',0.5],['Q-LIN7',0.25],['Q-HF8',0.75]],
        estratos=[[0,30],[30,60],[60,None]],eje='aparición',unidad_eje='apariciones',ancho=3,k=1,comparar=[[0,n//2],[n-n//2,n]],excluir=[str(n-1)])
def fixture(x):
    return [obs(i,v,grupo=i%2,minutos=(15,45,90)[i%3]) for i,v in enumerate(x)]
def state(v):
    if isinstance(v,str) and v in (NA,BAD,INC,UN,C,NR):return v
    if isinstance(v,list) and v and all(isinstance(r,str) and r in (NA,BAD,INC,UN,C) for r in v):return v[0]
    return V
def diagnosis(j,values,x,valid):
    keys=['01.10','05.04','03.05','05.07','05.03','07.07','08.06','08.08','09.04','02.01']
    raw=values['ED-'+keys[j-1]]['valor']
    if j==2 and state(raw)==V:
        high=values['ED-05.05']['valor']
        return [raw,high] if state(high)==V else high
    if j==10:
        groups={r.get('grupo') for r in valid}
        if len(groups)!=2 or None in groups:return UN
        a,b=[s.avg([r['valor'] for r in valid if r['grupo']==k]) for k in sorted(groups)]
        return b-a
    return raw
def metadata(key,g,j,n,unit,minutes,cov,o):
    if g==10:
        src=deps[key][0]
        if j==10:return 'n por grupo',unit
        return metadata('ED-'+src,*items['ED-'+src][:2],n,unit,minutes,cov,o)
    den=n
    if g==1:return (cov[:4] if j==10 else 'recuento'),('fracción' if j==10 else 'registros')
    if g==2:
        if j==4:den='Σ pesos'
        if j==5:den='n−2 floor(n alfa)'
    if g==3:
        if j in (5,7):den=n-1
        if j in (4,5):unit+='²'
        if j in (8,11):den='media'
        if j==8:unit='razón'
    if g==4 and j<=4:unit='registros' if j==1 else 'fracción'
    if g==5 and j<7:unit='modas' if j==6 else 'adimensional'
    if g==6:unit='registros'
    if g==7:
        if j<=4:unit='min y min²' if j==4 else 'min'
        if j>=7:den=minutes if j==7 else 'minutos individuales o por estrato';unit='eventos/90 min'
    if g==8:
        den=['serie','ventana','ventana','ventana−1','n válido acumulado','referencia','SS(t)','SS(x)','ventanas','serie'][j-1]
        if j==4:unit+='²'
        if j==7:unit+='/'+o.get('unidad_eje','paso')
        if j==8:unit='razón'
        if j==10:unit='registros'
    if g==9 and j in (2,3):den='s' if j==2 else 'MAD';unit='adimensional'
    if g==9 and j==5:unit='estado'
    return den,unit
def profile(rows,frame,k='OFF-01',mode='CORE',custom=(),params=None,sample='S',timings=None):
    start=time.perf_counter()
    o=params or {}
    cov=validate(rows,k,frame)
    if isinstance(cov,str):return dict(estado=cov,motivo='Identidad, dominio o marco incompatible',variable_id=k)
    valid=[r for r in rows if r['estado'] in ('ZERO','OBSERVED')]
    x=[r['valor'] for r in valid]
    seq=[r['valor'] if r['estado'] in ('ZERO','OBSERVED') else None for r in rows]
    t=[r.get('dia' if o.get('eje')=='calendario' else 'indice') for r in rows]
    n=len(x)
    minutes=[r.get('minutos') for r in valid]
    total=sum(minutes) if all(s.num(m) for m in minutes) else INC
    a=time.perf_counter()
    chosen=selection(mode,custom)
    if chosen is None:return dict(estado=BAD,motivo='Selección desconocida')
    contract=contracts[k]
    kind=contract['naturaleza']
    states={p:(rule(k,p)[0] if p in chosen else NR) for p in items}
    b=time.perf_counter()
    data={}
    cache={1:cov['conteos']}
    dg={}
    diag_time=0
    for p in items:
        g,j,label=items[p]
        if g==10 and j==1:diag_start=time.perf_counter()
        status=states[p]
        if status in (NA,UN,NR):v=status
        elif g!=1 and not x and p!='DG-01':v=NA
        elif g==10:v=diagnosis(j,data,x,valid)
        elif g==7 and j not in (5,6) and rows[0]['unidad']!='jugador-encuentro':v=C
        elif g in (6,8) and (g==8 or j==7) and (frame is None or cov['conteos'][0]!=len(rows)):v=INC
        elif kind=='categoría' and g!=1:
            if p=='ED-08.01':v=list(zip(t,seq))
            elif g==2:v=s.modes(x)
            elif g==5:v=len(s.modes(x))
            else:v=[ [r[0],r[1] if j==1 else r[2]] if j!=6 else r[0] for r in s.freq(x)]
        else:
            if g not in cache:cache[g]=calculate(g,x,valid,rows,o,sample,seq,t)
            v=cache[g][j-1]
        if p=='ED-01.01' and v is None:v=UN
        den,u=metadata(p,g,j,n,contract['unidad'],total,cov['conteos'],o)
        st=state(v)
        record=dict(estado=st,valor=v,parametros='configuracion',denominador=den,unidad=u,version=version,sample_id=sample)
        if g==10:
            record.update(estado_diagnostico={V:'DESCRIPTIVE',C:UN,NR:NA}.get(st,st),indicador=label,
                interpretacion='Descripción de la muestra' if st==V else 'Sin conclusión',limitacion='Sin inferencia predictiva',fuente='perfil')
            dg[p]=record
        else:data[p]=record
    end=time.perf_counter()
    if timings!=None:
        for i,dt in enumerate([a-start,b-a,diag_start-b,end-diag_start]):timings[i]+=dt
    return dict(profile_id=mode,sample_id=sample,variable_id=k,modalidad=rows[0]['modalidad'] if rows else UN,version=version,
        cobertura=cov,procedimientos=data,diagnosticos=dg,configuracion=o,limitaciones=['Sin inferencia','HA-10 abierto'],
        procedencia=cov['contexto'],estado=V,seleccion=sorted(chosen),contrato=contract['version'])
def results(p):return p['procedimientos']|p['diagnosticos']
def integral(p,mode):
    expected=set(items) if mode=='FULL' else core
    return p.get('profile_id')==mode and {k for k,r in results(p).items() if r['estado']==V}==expected



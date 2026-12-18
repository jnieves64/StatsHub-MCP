import nucleo as s
from nucleo import F,NA,BAD,UN,INC,num,avg,med,var
from series import *
from catalogo import code
def limits(x):return [min(x),max(x),max(x)-min(x)] if x else NA
def lines(x,levels):
    if not levels:return INC
    if not all(map(num,levels)):return BAD
    out=[]
    for t in levels:
        gt,ge,eq,le,lt=s.line(x,t)
        out.append([gt,lt,eq,ge,le])
    return out
def strata(pairs,bins):
    if not bins:return INC
    for i,(a,b) in enumerate(bins):
        if not num(a) or a<0 or b!=None and (not num(b) or a>=b):return BAD
        if i and (bins[i-1][1] is None or a<bins[i-1][1]):return BAD
    out=[]
    used=0
    for lo,hi in bins:
        selected=[(n,t) for n,t in pairs if t>=lo and (hi is None or t<hi)]
        used+=len(selected)
        n=sum(x for x,t in selected)
        minutes=sum(t for x,t in selected)
        out.append([len(selected),n,minutes,F(90*n)/minutes if minutes else NA])
    return out if used==len(pairs) else INC
def rates(x,rows,bins):
    t=[r.get('minutos') for r in rows]
    if any(v is None for v in t):return [INC]*4+[sum(x),avg(x)]+[INC]*4
    if not all(num(v) and v>=0 for v in t):return [BAD]*10
    out=[sum(t),avg(t),med(t),[max(t)-min(t),var(t,False),var(t)],sum(x),avg(x)]
    if not all(t):return out+[UN]*4
    pairs=list(zip(x,t))
    vals=[F(90*n)/m for n,m in pairs]
    return out+[F(90*sum(x))/sum(t),avg(vals),dict(valores=vals,mediana=med(vals),masa=s.freq(vals),pares=pairs),strata(pairs,bins)]
def sensitivity(x,ids,alpha,exclude,sample):
    if alpha==None or exclude==None:return INC
    if not set(exclude)<=set(ids) or len(set(exclude))!=len(exclude):return BAD
    means=s.robust(x,alpha)
    if means==BAD:return BAD
    alt=[v for i,v in zip(ids,x) if i not in exclude]
    return [dict(sample_id=sample+'/'+k,media=v,n=n) for k,v,n in zip(['original','recorte','winsor','exclusión'],[avg(x),*means,avg(alt)],[len(x),len(x)-2*int(len(x)*F(str(alpha))),len(x),len(alt)])]
def context(flag,record=None):
    if not record:return 'STATISTICAL_FLAG' if flag else 'CONTEXT_UNVERIFIED'
    if record.get('tipo') not in ('CONTEXT_DOCUMENTED','DATA_ERROR_CONFIRMED') or not record.get('evidencia'):return UN
    return record['tipo']
def configured(key,o):
    needs={'ED-02.04':'pesos','ED-02.05':'alfa','ED-02.06':'alfa','ED-05.04':'baja','ED-05.05':'alta',
        'ED-07.10':'estratos','ED-08.06':'comparar','ED-08.09':'comparar','ED-09.04':'excluir'}
    return needs.get(key) is None or needs[key] in o
def calculate(g,x,valid,rows,o,sample,seq,t):
    n=len(x)
    if g==2:
        ab=s.robust(x,o['alfa']) if 'alfa' in o else INC
        return [avg(x),med(x),s.modes(x),s.weighted(x,o['pesos']) if 'pesos' in o else INC,*(ab if type(ab)==list else [ab]*2)]
    if g==3:
        return [*limits(x),var(x,False),var(x),s.sd(x,False),s.sd(x),s.cv(x),s.fences(x)[2],s.mad(x),s.dispersion(x)]
    if g==4:
        freq=s.freq(x)
        support=[r[0] for r in freq]
        mass=[[k,v] for k,c,v in freq]
        params=o.get('cuantiles',[('Q-EMP',0.5)])
        return [[[k,c] for k,c,v in freq],mass,mass,[[v,s.cdf(x,v)] for v in support],[s.quant(x,p,m) for m,p in params] if params else INC,support]
    if g==5:
        def concentration(k):
            if k not in o:return INC
            bounds=o[k]
            return s.region(x,*bounds) if len(bounds)==2 and all(map(num,bounds)) else BAD
        excess=s.shape(x,4)
        return [[s.shape(x,3),s.shape(x,3,True)],[excess+3 if num(excess) else excess,excess,s.shape(x,4,True)],F(x.count(0),n),concentration('baja'),concentration('alta'),len(s.modes(x)),avg(x)-med(x)]
    if g==6:
        multi=lines(x,o.get('lineas'))
        if isinstance(multi,str):return [multi]*7
        return [*multi[0],multi,sequence(seq,t,o['lineas'][0],o.get('eje'))]
    if g==7:return rates(x,valid,o.get('estratos'))
    if g==8:
        axis=o.get('eje')
        if axis not in ('aparición','calendario') or not o.get('unidad_eje'):return [INC]*10
        w=windows(seq,t,o.get('ancho',3),axis)
        if w==BAD:return [BAD]*10
        gap=None in seq or axis=='aparición' and any(b-a!=1 for a,b in zip(t,t[1:]))
        cmp=INC if gap or 'comparar' not in o else s.compare(x,*o['comparar'])
        lag=INC if gap else ac(x,t,o.get('k',1),axis,o['unidad_eje'])
        change=cmp if isinstance(cmp,str) else dict(diferencia=cmp[2],estado='DESCRIPTIVE',solapada=cmp[4])
        return [list(zip(t,seq)),*w,prefix(seq),cmp,INC if gap else slope(x,t),lag,change,sequence(seq,t,o['lineas'][0],axis) if o.get('lineas') else INC]
    if g==9:
        fence=s.fences(x)
        ids=[r['encuentro'] for r in valid]
        flags=[i for i,v in zip(ids,x) if v<fence[-2] or v>fence[-1]]
        u,m,sd,d=avg(x),med(x),s.sd(x),s.mad(x)
        return [dict(limites=fence,senales=flags),[(v-u)/sd for v in x] if num(sd) and sd else NA,
            [F(1349,2000)*(v-m)/d for v in x] if d else NA,sensitivity(x,ids,o.get('alfa'),o.get('excluir'),sample),
            [[i,context(i in flags,o.get('contexto',{}).get(i))] for i in ids]]


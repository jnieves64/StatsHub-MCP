from catalogo import contracts
from nucleo import BAD,NA,UN,INC,num,F
from collections import Counter
C='INCOMPATIBLE'
def obs(i,x,k='OFF-01',**extra):
    return dict(encuentro=str(i),entidad='J',id=k,version='1.0',unidad='jugador-encuentro',periodo='REG',modalidad='original',
                indice=i,dia=i,valor=x,estado='NULL' if x is None else 'ZERO' if x==0 else 'OBSERVED',minutos=90,fuente='sintética',revision='1')|extra
def domain(t,x):
    if t=='conteo':return type(x)==int and x>=0
    if t=='binaria':return type(x)==int and x in (0,1)
    if t=='categoría':return type(x)==str and bool(x.strip())
    if t=='instante':return isinstance(x,dict) and x.get('periodo') in ('H1','H2') and x.get('reloj') in ('local','absoluto') and domain('duración',x.get('minuto'))
    return num(x) and x>=0 and (t!='proporción' or x<=1)
def validate(rows,k,frame):
    if k not in contracts:return BAD
    c=contracts[k]
    ids=isinstance(frame,(list,tuple))
    if ids and (len(set(frame))!=len(frame) or not all(type(e)==str and e for e in frame)):return BAD
    n=len(frame) if ids else frame
    if n is not None and (type(n)!=int or n<len(rows)):return BAD
    got={}
    sets=[[],[],[]]
    context=None
    states=Counter()
    for r in rows:
        key=r.get('encuentro')
        if not key or key in got:return BAD
        if r.get('id')!=k or r.get('version')!=c['version'] or r.get('unidad') not in c['observacion'] or r.get('periodo') not in c['periodos'] or r.get('modalidad') not in ('original','ajustada'):return C
        ctx=(r.get('entidad'),r['modalidad'],r['unidad'],r['periodo'],r.get('fuente'),r.get('revision'))
        if not all(ctx):return BAD
        if context and ctx!=context:return C
        context=ctx
        state=r.get('estado')
        v=r.get('valor')
        if state not in ('OBSERVED','ZERO','NULL','ABSENT',NA,BAD):return BAD
        if state in ('ZERO','OBSERVED'):
            if not domain(c['naturaleza'],v) or (state=='ZERO')!=(v==0):return BAD
            sets[2].append(key)
        elif state!=BAD and v is not None:return BAD
        if state!='ABSENT':
            sets[0].append(key)
            if state!=NA:sets[1].append(key)
        got[key]=r
        states[state]+=1
    if ids and not set(got)<=set(frame):return C
    d,e,v=map(len,sets)
    ratios=[UN if b is None else F(a,b) if b else NA for a,b in ((d,n),(v,e),(v,n))]
    counts=[n,d,e,v,states['ZERO'],states['NULL'],n-d if n!=None else UN,states[BAD],states[NA],ratios]
    return dict(conteos=counts,conjuntos=sets,marco=frame,contexto=context,modo='identificado' if ids else 'cuantitativo' if n!=None else 'desconocido')



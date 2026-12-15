import time,copy,types,math
from adenda import *
assert canon(expanded())==canon(read('inventario_autorizado.json'))
import estadistica as s, entrada as en
from diagnostico import diagnose

def sample(x):
    return [en.observation(i,v,grupo='A' if i<len(x)//2 else 'B') if type(v) is int else en.observation(i,None,estado=v) for i,v in enumerate(x)]
def call(op,args,m=s,h=en):
    args=copy.deepcopy(args)
    x=args[0] if args else []
    if op=='cause':
        rows=sample([2,2])
        rows[1].update({'desconocida':{'id':'FAKE'},'identidad':{'entidad':''},'periodo':{'encuentro':'0','periodo':'H1+añadido'},'duplicado':{'encuentro':'0'},'version':{'version':'2'},'modalidad':{'modalidad':'ajustada'}}[x])
        report=h.profile(rows)
        return report['causas'][0][1] if report['estado']==I and report['originales']==rows else None
    if op=='profile_half': return h.profile([h.observation(1,0.5,'DIS-04')])['media']
    if op=='mixed':
        v=h.profile([h.observation(1,0,minutos=0),h.observation(2,3,minutos=60)])
        return [v['intensidades'],v['causa_exposicion']]
    if op=='cover': return h.coverage(sample(x))
    if op=='clean': return h.validate(sample(x))
    if op=='one': return h.validate([h.observation(1,args[1],x)])
    if op=='iqr': return m.fences(x)[2]
    if op=='totals': return [sum(v[i] for v in m.freq(x)) for i in (1,2)]
    if op=='curve': return [m.cdf(x,k) for k in range(-1,7)]
    if op=='jumps':
        p=F(0)
        for k,n,r in m.freq(x):
            q=m.cdf(x,k)
            if q<p or q-p!=r: return False
            p=q
        return p==1
    if op=='zero': return m.region(h.validate(sample(x)),0,0)
    if op=='partition':
        gt,_,eq,_,lt=m.line(*args)
        return gt+eq+lt
    if op=='roll': return m.rolling(*args[:3],getattr(m,args[3]))
    if op=='change':
        v=diagnose(sample(x))[6]
        return [v['resultado'],v['estado']]
    if op=='immutable':
        m.extremes(x)
        return x
    if op=='applicable': return h.applicable(x)
    if op=='identity':
        rows=sample([2,2])
        rows[1].update({'duplicado':{'encuentro':'0'},'desconocida':{'id':'FAKE'},'version':{'version':'2'},'revision':{'revision':'2'},'modalidad':{'modalidad':'ajustada'},'unidad':{'unidad':'equipo-encuentro'},'iguales':{}}[x])
        if x=='desconocida': rows=rows[1:]
        return h.validate(rows)
    if op=='integrated': return [v['resultado'] for v in diagnose(sample(x))]
    if op=='schema':
        dg=diagnose(sample(x))
        return len(dg)==10 and all(v['id']==f'DG-{j:02}' and v['estado']=='DESCRIPTIVE' and v['fuente']==['sintética'] and len(v['muestra'])==6 and v['version']=='1.0.0' and v['limitacion'] and v['interpretacion'] and not {'prediccion','probabilidad','score'}.intersection(v) for j,v in enumerate(dg,1))
    if op=='states':
        return [diagnose([])[0]['estado'],diagnose(sample([-1]))[0]['estado'],diagnose([en.observation(0,2,minutos=0)])[5]['estado'],diagnose(sample([1,'ABSENT',3]))[7]['estado']]
    if op=='unordered': return [m.avg(x),m.med(x),m.var(x),m.freq(x),m.mad(x)]
    if op=='order': return [m.temporal(x,t),m.temporal(x,t,1)]
    if op=='scale': return [m.avg(x),m.var(x),m.cv(x),m.shape(x,3),m.shape(x,4),m.dispersion(x)]
    if op=='combine':
        n=sum(map(len,args))
        u=sum(len(y)*m.avg(y) for y in args)/n
        ss=sum(m.ss(y)+len(y)*(m.avg(y)-u)**2 for y in args)
        freq={}
        for y in args:
            for k,count,_ in m.freq(y): freq[k]=freq.get(k,0)+count
        return [u,ss,[[k,v,F(v,n)] for k,v in sorted(freq.items())]]
    if op=='pop': return m.var(x,False)
    return getattr(m,op)(*args)

def equal(ref,v):
    if isinstance(ref,list): return type(v) is list and len(ref)==len(v) and all(equal(a,b) for a,b in zip(ref,v))
    if type(ref) is float: return math.isfinite(v) and math.isclose(ref,v,abs_tol=1e-12,rel_tol=1e-12)
    if type(ref) in (int,F): return type(v) in (int,F) and ref==v
    return type(ref)==type(v) and ref==v
def mutate():
    out=[]
    for i,(module,old,new,g,name) in enumerate(mutations,1):
        src=Path(module+'.py').read_text(encoding='utf-8-sig')
        assert src.count(old)==1,old
        tmp=types.ModuleType('transitorio')
        altered=src.replace(old,new)
        exec(compile(altered,'transitorio','exec'),tmp.__dict__)
        group=f'PT-D{g:02}'
        row=next(r for r in cases if r[:2]==(group,name))
        _,_,ref,op,args=row
        original=call(op,args)
        changed=call(op,args,**({'h':tmp} if module=='entrada' else {'m':tmp}))
        out.append(dict(id=i,prueba=group,subcaso=name,control=original,esperado=ref,incorrecto=changed,antes=old,despues=new,
            sha_mutado=sha(altered.encode()),detectada=equal(ref,original) and not equal(ref,changed)))
    return out
def run(dest):
    start=time.time()
    results=[]
    for group,name,ref,op,args in cases:
        if group in blocked:
            v=None
            state='BLOCKED'
        else:
            try:
                v=call(op,args)
                state='PASS' if equal(ref,v) else 'FAIL'
            except Exception as err:
                v=repr(err)
                state='FAIL'
        results.append(dict(grupo=group,caso=name,esperado=ref,obtenido=v,estado=state))
    result=dict(casos=results,mutaciones=mutate(),diagnostico=diagnose(sample(a)))
    save(dest+'.json',result)
    save(dest+'_meta.json',dict(pid=os.getpid(),inicio=start,segundos=time.time()-start,python=sys.version,ejecutable=sys.executable))
if __name__=='__main__': run(sys.argv[1])



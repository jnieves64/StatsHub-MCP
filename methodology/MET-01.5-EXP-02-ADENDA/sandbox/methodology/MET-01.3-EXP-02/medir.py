from perfiles import *
import random,tracemalloc
def measure(i,mode,rep,n,m):
    seed=130200+i*100+rep
    rng=random.Random(seed)
    opts=options(m)
    phases=[0.0]*4
    clock=time.perf_counter
    preparation=serialization=length=done=peak=0
    checksum=hashlib.sha256()
    tracing=rep==1
    if tracing:tracemalloc.start()
    began=clock()
    templates=fixture([0]*m)
    frame=[v['encuentro'] for v in templates]
    preparation+=clock()-began
    for j in range(n):
        if not tracing and j==0:tracemalloc.start()
        t=clock()
        rows=[]
        for idx,r in enumerate(templates):
            v=idx if idx<2 else rng.randrange(10)
            rows.append(r|dict(entidad=str(j),valor=v,estado='OBSERVED' if v else 'ZERO'))
        preparation+=clock()-t
        p=profile(rows,frame,mode=mode,params=opts,sample=f'{i}-{j}',timings=phases)
        if not integral(p,mode):raise ValueError([(k,v['estado']) for k,v in results(p).items() if v['estado'] not in (V,NR)])
        t=clock()
        raw=canon(p)
        serialization+=clock()-t
        length+=len(raw)
        checksum.update(raw)
        done+=1
        if not tracing and j==0:
            peak=tracemalloc.get_traced_memory()[1]
            tracemalloc.stop()
    elapsed=clock()-began
    if tracing:
        peak=tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
    used=sorted(k for k,v in results(p).items() if v['estado']==V)
    return dict(id=f'RC-F{i:02}.{mode}.{rep}',semilla=seed,perfil=mode,completados=done,n=m,observaciones=done*m,
        preparacion=preparation,validacion=phases[0],aplicabilidad=phases[1],calculo=phases[2],diagnostico=phases[3],serializacion=serialization,
        total=elapsed,perfiles_s=done/elapsed,pico_python_bytes=peak,tracemalloc='completa' if tracing else 'solo primer perfil',
        bytes=length,ejecutados=len(used),omitidos=82-len(used),lista=used,no_solicitados=sorted(set(items)-set(used)),sha256=checksum.hexdigest())
def run():
    rows=[]
    for i,(n,m) in enumerate(load('fixtures.json')['scenarios'],1):
        for mode in ('CORE','FULL'):
            for rep in (1,2,3):
                r=measure(i,mode,rep,n,m)
                print(r['id'],r['total'],flush=True)
                rows.append(r)
                table('resultados_rendimiento.csv',rows)
if __name__=='__main__':run()


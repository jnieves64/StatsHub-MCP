import random,tracemalloc,time
from plan import scenarios
from entrada import *
from base import canon,table,sha
def bench():
    out=[]
    for i,(n,m) in enumerate(scenarios,1):
        for j in (1,2,3):
            seed=13000+i*100+j
            rng=random.Random(seed)
            clock=time.perf_counter
            tracemalloc.start()
            start=clock()
            templates=[observation(k,0) for k in range(m)]
            elapsed=[clock()-start,0.,0.,0.]
            size=done=0
            for p in range(n):
                a=clock()
                rows=[]
                for tpl in templates:
                    v=rng.randrange(9)
                    rows.append(tpl|dict(entidad=str(p),valor=v,estado='OBSERVED' if v else 'ZERO'))
                b=clock()
                x=validate(rows)
                c=clock()
                if x==BAD or len(x)!=m: raise ValueError(p)
                result=[p,len(x),avg(x),med(x),var(x),freq(x),exposure([(v,90) for v in x])]
                d=clock()
                size+=len(canon(result).encode())
                stop=clock()
                for k,delta in enumerate([b-a,c-b,d-c,stop-d]): elapsed[k]+=delta
                done+=1
            duration=clock()-start
            peak=tracemalloc.get_traced_memory()[1]
            tracemalloc.stop()
            out.append(dict(escenario=f'RC-{i:02}.{j}',semilla=seed,perfiles=n,observaciones=m,completados=done,
                preparacion_s=elapsed[0],validacion_s=elapsed[1],calculo_s=elapsed[2],serializacion_s=elapsed[3],
                total_s=duration,perfiles_s=done/duration,observaciones_s=done*m/duration,pico_python_bytes=peak,bytes_resultado=size))
            table('resultados_rendimiento.csv',out)
            print(out[-1]['escenario'],duration,flush=True)
    return out
if __name__=='__main__': bench()


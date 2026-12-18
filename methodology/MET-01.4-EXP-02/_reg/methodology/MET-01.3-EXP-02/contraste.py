"""Contraste del generador antes y después de hacer explícita la asignación de grupos."""
from perfiles import *
from verificar import digest
import random
def compare():
    # Representación directa de las filas utilizadas por el proceso de medición.
    checks=[]
    for i,(n,m) in enumerate(load('fixtures.json')['scenarios'],1):
        for rep in (1,2,3):
            seed=130200+i*100+rep
            rng=random.Random(seed)
            data=[j if j<2 else rng.randrange(10) for j in range(m)]
            original=[dict(encuentro=str(j),entidad='0',id='OFF-01',version='1.0',unidad='jugador-encuentro',periodo='REG',modalidad='original',
                    indice=j,dia=j,valor=x,estado='OBSERVED' if x else 'ZERO',minutos=(15,45,90)[j%3],fuente='sintética',revision='1',grupo=j%2)
                    for j,x in enumerate(data)]
            actual=[r|dict(entidad='0') for r in fixture(data)]
            assert original==actual
            # Los valores 0 y 1 cubren las ramas de estado de la plantilla para cualquier perfil.
            for v in (0,1):
                plantilla=fixture([v]*m)
                assert all(r['grupo']==j%2 and r['minutos']==(15,45,90)[j%3] for j,r in enumerate(plantilla))
            checks.append(dict(semilla=seed,n=m,referencia=sha(canon(original)),actual=sha(canon(actual)),alcance='primer perfil y ramas ZERO/OBSERVED'))
    before=load('preliminar.json')
    after=load('A.json')
    assert before['perfiles'][:3]==after['perfiles'][:3]
    oldfd=before['perfiles'][3]
    newfd=after['perfiles'][3]
    assert oldfd['procedimientos']==newfd['procedimientos']
    changed={k:[v,newfd['diagnosticos'][k]] for k,v in oldfd['diagnosticos'].items() if v!=newfd['diagnosticos'][k]}
    assert set(changed)=={'DG-10'} and changed['DG-10'][1]['estado']==UN
    diff=[(u['grupo'],u['caso'],u['obtenido'],v['obtenido']) for u,v in zip(before['casos'],after['casos']) if u!=v]
    assert diff==[('PT-D58','sin grupos','VALID','UNVERIFIED')]
    save('contraste_generador.json',dict(FD06=changed,plantillas=checks,diferencias=diff,identidad_nucleo=digest('nucleo.py')==digest(old/'estadistica.py')))
if __name__=='__main__':compare()



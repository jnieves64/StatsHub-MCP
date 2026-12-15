from plan import *
from congelar import freeze
assert canon(freeze())==canon(read('inventario.json'))
# Autorización específica. No se toca el plan inicial.
for i,(g,name,ref,op,args) in enumerate(cases):
    if name=='FD01 original':
        cases[i]=(g,'FD01 autorizado',9*sqrt(6)/32 if g=='PT-D17' else F(-21,32),op,args)
blocked.clear()
for name,ref in [('desconocida','IDENTIFICADOR_DESCONOCIDO'),('identidad','IDENTIDAD_INCOMPLETA'),('periodo','SOLAPAMIENTO'),('duplicado','DUPLICADO'),('version','VERSION_CONTRADICTORIA'),('modalidad','MODALIDAD_INCOMPATIBLE')]:
    add(28,'causa '+name,ref,'cause',name)
add(2,'proporción 0.5',F(1,2),'profile_half')
add(21,'mezcla 0/0 y 3/60',[U,'EXPOSICION_NULA_AMBIGUA'],'mixed')
def expanded():
    return dict(inicial=sha(Path('inventario.json').read_bytes()),adenda=sha(Path('adenda.py').read_bytes()),casos=[(g,k,v) for g,k,v,_,_ in cases]+extra())
if __name__=='__main__':
    assert not Path('inventario_autorizado.json').exists()
    save('inventario_autorizado.json',expanded())
    print(len(expanded()['casos']))


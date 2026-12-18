from plan import *
def freeze():
    listed=[(g,k,v) for g,k,v,op,args in cases]+extra()
    assert len(set((g,k) for g,k,v in listed))==len(listed)
    return dict(casos=listed,sha256={p.name:sha(p.read_bytes()) for p in map(Path,['plan.py','fixtures.json','oraculo.py','referencias.json','criterios_aceptacion.md','protocolo.md'])})
if __name__=='__main__':
    assert not Path('inventario.json').exists()
    save('inventario.json',freeze())
    print(len(freeze()['casos']))


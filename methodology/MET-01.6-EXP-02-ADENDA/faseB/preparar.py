from soporte import *
assert not any(R.iterdir())
protected=original()
put('antesB.json',dict(faseA=protected,inventario=inventory()))
put('selloB.json',dict(fecha=stamp(),autorizacion='CA-AD01 aprobado con tres salvedades. Fase B autorizada por el usuario.',archivos=hashes(H),selloA=protected['sello.json'],plan=protected['plan.json']))
for p in (W/'dos').rglob('*'):
 if p.is_file():
  q=R/p.relative_to(W/'dos');q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
assert hashes(R)==get('fuentes.json')['refs']['dos']
put('origen.json',dict(fecha=stamp(),copia=hashes(R)))
print(len(hashes(R)))
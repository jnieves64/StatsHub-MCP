from verificarRF import *
f={p.name:p.read_bytes() for p in E.iterdir() if p.is_file() and p.suffix in ('.md','.py','.json') and p.name not in ['manifest.json','acta_verificacion_RF.json']}
for k in ['colectivo.py','ajuste.py']:
 f['motor/'+k]=(L/k).read_bytes()
 f['diff/'+k+'.diff']=diff(k).encode()
for p in [W/'custodia.py',W/'lanzar.py',W/'oraculo.py',W/'plan.json',H/'soporte.py',H/'rutas.py',H/'comparadorB.py',L/'puente.py',L/'plan.py',L/'probar.py']:
 f['soporte/'+p.name]=p.read_bytes()
manifest={k:dict(bytes=len(v),sha256=sha(v)) for k,v in f.items()}
f['manifest.json']=dump(manifest).encode()
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in sorted(f.items()):z.writestr(k,v)
with zipfile.ZipFile(buf) as z:print(verify(z))
write('manifest.json',manifest)
with (E/name).open('xb') as out:out.write(buf.getvalue())

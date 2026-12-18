from verificar import *
files={p.relative_to(J).as_posix():p.read_bytes() for p in J.rglob('*') if p.is_file() and p.name not in ('manifest.json','acta_verificacion_MET-01.7.json',name)}
manifest={k:dict(bytes=len(v),sha256=sha(v)) for k,v in files.items()}
files['manifest.json']=dump(manifest).encode()
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in sorted(files.items()):z.writestr(k,v)
with zipfile.ZipFile(buf) as z:print(verify(z))
put('manifest.json',manifest)
with (J/name).open('xb') as f:f.write(buf.getvalue())

from verificarA import *
for k in ['baseline','baseline_extra','baseline_rutas']:
 name=k+'.json';(W/name).write_bytes((W/'dos'/name).read_bytes())
save('despues.json',inventory())
assert get('antes.json')==get('despues.json')
paths=[p for p in sorted(W.iterdir()) if p.is_file() and p.suffix in ('.py','.json','.md') and p.name not in ('manifest.json','preacta_CA-AD01.json')]
save('manifest.json',{p.name:dict(bytes=p.stat().st_size,sha256=sha(p.read_bytes())) for p in paths})
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for p in paths+[W/'manifest.json']:z.write(p,p.name)
with zipfile.ZipFile(buf) as z:print(verify(z)['miembros'])
with (W/(W.name+'_preedicion.zip')).open('xb') as f:f.write(buf.getvalue())

from verificarB import *
data={p.name:p.read_bytes() for p in H.iterdir() if p.is_file() and p.suffix in ['.py','.json','.md'] and p.name not in ('manifest.json','acta_CA-AD08.json')}
for k in ['transporte.py','ajuste.py','colectivo.py']:
 data['motor/'+k]=(R/k).read_bytes()
 data[k+'.diff']=diff(k).encode()
for k in ['plan.json','sello.json','oraculo.py','custodia.py','lanzar.py','preacta_CA-AD01.json','comparar.py','plan_rutas.md']:
 data['faseA/'+k]=(W/k).read_bytes()
for k in ['cambios.diff','regresiones_conservadas.json','expectativas_correctivas.json','expectativas.json','fixtures_correctivos.json','mutaciones_correctivas.csv','mutaciones_anteriores.csv']:
 data['historico/'+k]=(T/k).read_bytes()
manifest={k:dict(bytes=len(v),sha256=sha(v)) for k,v in data.items()}
data['manifest.json']=dump(manifest).encode()
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in sorted(data.items()):z.writestr(k,v)
with zipfile.ZipFile(buf) as z:print(verify(z))
put('manifest.json',manifest)
with (H/zipname).open('xb') as f:f.write(buf.getvalue())

from verificar import *
check()
out=Path('MET-01.3-EXP-02_evidencias_auditoria.zip')
names=sorted([*load('manifest.json'),'manifest.json'])
with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in names:
        assert Path(name).name==name and Path(name).suffix in ('.md','.csv','.py','.json')
        z.write(name,name)
h=digest(out)
Path('zip_sha256.txt').write_text(h,encoding='ascii')
check()
print(out.resolve(),len(names),out.stat().st_size,h)


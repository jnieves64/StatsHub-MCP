from base4 import *
from verificar import package,tests,meta,read
import zipfile
tests()
assert len(read('criterios.csv'))==10 and all(r['estado']=='PASS' for r in read('criterios.csv'))
zipname='MET-01.4-EXP-02_evidencias_auditoria.zip'
files={p.name:p.read_bytes() for p in X.iterdir() if p.is_file() and p.name not in ('manifest.json',zipname)}
for n,b in files.items():
 t=b.decode('utf-8-sig')
 assert Path.home().name.casefold() not in t.casefold() and not re.search(r'(?i)[a-z]:[\\/]+users[\\/]|-{5}BEGIN .*PRIVATE KEY-{5}|[\w.+-]+@[\w.-]+\.[a-z]{2,}|https?://[^/\s]+:[^/\s]+@',t),n
save(X/'manifest.json',{n:meta(b) for n,b in files.items()})
files['manifest.json']=(X/'manifest.json').read_bytes()
with zipfile.ZipFile(X/zipname,'x',zipfile.ZIP_DEFLATED) as z:
 for n,v in sorted(files.items()):z.writestr(n,v)
package()
print(X/zipname,len(files),meta((X/zipname).read_bytes()))

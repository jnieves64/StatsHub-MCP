from pathlib import Path
import sys,json,zipfile,subprocess,hashlib
D=Path(__file__).resolve().parent
Z=D.parent
sys.path[:0]=[str(D),str(Z)]
import pre,validar,verificar
from pre import load,sha
def save(k,v):(D/(k+'.json')).write_text(json.dumps(v,ensure_ascii=False,sort_keys=True,allow_nan=False),encoding='utf8')
original=Z/'MET-01.5_evidencias_auditoria.zip'
assert sha(original)==sha(D/'original_BLOCKED.zip')=='dd868e8bfdd7e2fe0a87158e260e3582d97c426c35f538ac437cb5f13424f3ba'
with zipfile.ZipFile(original) as a:
 assert not a.testzip()
 files={'inicial/'+k:a.read(k) for k in a.namelist()}
 assert all((Z/k).read_bytes()==a.read(k) for k in a.namelist())
 assert verificar.verify(a.read)==load(Z/'resultados.json')
before=load(Z/'antes.json')
assert pre.inventory()==before
for k,h in load(Z/'entorno.json')['documentos'].items():assert sha(Path.home()/'Downloads'/k)==h
save('final',pre.inventory())
c=D/'_reg'/'methodology'/'MET-01.3-EXP-02'
r=load(c/'resultados_regresion.json')
a=r['met012']
assert a['conforme'] and r['exp01']
now=load(c/'resultados.json')
data={'2':a['subcasos'],'3':r['casos'],'3-EXP-02':now['casos']}
save('historicas',data)
procs={}
for k,meta,h in [('2',a['meta'],a['hashes']),('3',r['procesos'],r['hashes']),('3-EXP-02',[load(c/(i+'_meta.json')) for i in 'AB'],[sha(c/(i+'.json')) for i in 'AB'])]:
 orig=load(Z.parent/('MET-01.'+k)/'resultados.json')
 assert data[k]==orig.get('casos',orig.get('subcasos'))
 procs[k]=dict(pid=[x['pid'] for x in meta],hashes=h,referencia=orig.get('hashes',orig.get('sha256'))[0])
save('procesos',procs)
save('integrados',{'3':dict(mutaciones=r['mutaciones'],mediciones=r['rendimiento']),'3-EXP-02':dict(mutaciones=load(c/'A.json')['mutaciones'],mediciones=[load(c/f'rc{i}.json') for i in range(24)])})
def read(k):return files[k] if k in files else (D/k).read_bytes()
save('consolidado',validar.records(read))
criteria=load(Z/'criterios.json')
assert criteria[13]['estado']=='BLOCKED'
criteria[13]['estado']='PASS'
save('criterios',criteria)
for k in 'final.json historicas.json procesos.json integrados.json consolidado.json criterios.json continuar.py consolidar.py validar.py informe.md'.split():
 files[k]=read(k)
for k,b in files.items():
 assert str(Path.home()).lower() not in b.decode('utf-8-sig').lower() and 'c:'+chr(92) not in b.decode('utf-8-sig').lower(),k
save('manifest',{k:validar.sha(b) for k,b in files.items()})
p=Z/'MET-01.5_evidencias_auditoria_completadas.zip'
with zipfile.ZipFile(p,'x',zipfile.ZIP_DEFLATED) as out:
 for k,b in files.items():out.writestr(k,b)
 out.write(D/'manifest.json','manifest.json')
subprocess.run([sys.executable,'-I','-B','-S',str(D/'validar.py'),str(p)],check=True)

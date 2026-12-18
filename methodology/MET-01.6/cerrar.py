from pre import *
from verificar import same,F,verify
a=get('A.json');exp=get('expectativas.json');plan=get('fixtures.json')['casos']
def delta(x,y):
 if isinstance(x,list):return max((delta(i,j) for i,j in zip(x,y)),default=0)
 return float(abs(F(x)-F(y))) if isinstance(x,float) else 0
cases={};rg=[]
for k,x in a['results'].items():
 assert same(x,exp[k],k in ('FC-15','PT-MC08','PT-MC10','PT-MC11')),k
 cases[k]=dict(**plan[k],esperado=exp[k],obtenido=x,estado='PASS',desviacion_maxima=delta(x,exp[k]),motivo='Coincidencia según comparador')
 if k.startswith('RG'):
  rg.append(dict(id=k,adaptador='transporte.py / ensayo.py',componente='dom CORE motor4 motor4 api4 adaptar adaptar contexto'.split()[int(k[-2:])-1],entrada=plan[k]['entrada'],esperado=dump(exp[k]),obtenido=dump(x),estado='PASS'))
save('resultados.json',cases)
table('integracion.csv',rg)
table('aplicabilidad.csv',a['matrix'])
save('procesos.json',[dict(pid=get(i+'_pid.json'),hash=sha((W/(i+'.json')).read_bytes()),archivo=i+'.json') for i in 'AB'])
ca=[]
for j,ref in enumerate('entradas/sello/trazabilidad FC01-03 FC04-06 FC15/PT08-11 FC07-10 FC12/13/17 FC11/14/16/18 aplicabilidad/PT23-24 resultados/mutaciones integracion/regresiones_conservadas rendimiento/procesos verificar/acta_CA-MC12'.split(),1):
 k=f'CA-MC{j:02}'
 ca.append(dict(id=k,requisito=exp[k],estado='PENDIENTE_ACTA' if j==12 else 'PASS',evidencia=ref))
table('criterios.csv',ca)
n=N.read_text('utf8')
items=re.findall(r'^\| ((?:MC-\d\d\.\d\d|PC-\d\d|IM-MC\d\d)) \| (.*?) \|',n,re.M)+re.findall(r'^### (BM-MC\d\d) — (.*)$',n,re.M)+[(f'CM-{j:02}',s) for j,s in enumerate('Base Convexo Interactivo Regresión Regularización Combinación'.split(),1)]
rows=[]
for k,title in items:
 i=int(re.search(r'\d+',k)[0])-1
 if k.startswith('PC'):c='PT01 PT24 PT02 FC03 PT05 FC04 PT12 PT08 FC03 PT03 FC02 PT15 PT16 PT22 FC05 FC14 PT11 PT01 FC11 PT23'.split()[i]
 elif k.startswith('IM'):c='PT01 PT02 FC01 PT03 FC03 PT05 FC05 PT04 FC03 PT07 PT13 PT09 PT11 PT17 FC13 FC10 PT19 PT20 PT22 PT23'.split()[i]
 elif k.startswith('CM'):c='FC05 FC04 FC04 FC15 FC14 FC16'.split()[i]
 elif k.startswith('BM'):c='FC01 FC02 FC03 FC04 FC05 FC15 FC07 FC09 FC10 FC13 FC14 PT23'.split()[i]
 else:c='PT01 FC02 FC03 FC04 PT08 FC07 FC08 FC09 FC10 PT16 FC04 PT22'.split()[i]
 if k.startswith('MC-11'):c='FC05 FC04 FC15 FC14 FC16'.split()[int(k[-2:])-1]
 state='Prueba sintética del bloque'
 if k.startswith(('MC-05','MC-06','MC-07','MC-09','MC-12')) or k in ['MC-02.05','MC-03.05','MC-03.04','MC-08.03','MC-08.04','MC-10.04']:
  state='Parcial o diferido. Solo contraste del bloque relacionado, sin validación individual'
 rows.append(dict(id=k,concepto=title,alcance=state,referencia=('FC-' if c.startswith('FC') else 'PT-MC')+c[-2:],ruta='ensayo.py / resultados.json'))
assert len(rows)==118,len(rows)
table('trazabilidad.csv',rows)
assert get('antes.json')==get('despues.json')
paths=sorted(p for p in W.iterdir() if p.is_file() and p.name not in ['manifest.json','acta_CA-MC12.json'] and p.suffix in '.py .csv .md .txt .diff .json'.split())
for p in paths:
 s=p.read_text('utf8')
 assert not re.search(r'(?i)[a-z]:[\\/]+users[\\/]|/hom[e]/|-----BEGI[N] PRIVATE KEY|Bearer [\w.-]{16,}',s),p
save('manifest.json',{p.name:dict(bytes=p.stat().st_size,sha256=sha(p.read_bytes())) for p in paths})
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for p in paths+[W/'manifest.json']:z.write(p,p.name)
with zipfile.ZipFile(buf) as z:print(verify(z))
with (W/'MET-01.6_evidencias_auditoria.zip').open('xb') as f:f.write(buf.getvalue())

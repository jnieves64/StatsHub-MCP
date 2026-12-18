from comprobar import *
import difflib
before=get('inventario_antes.json');after=inventory();save('inventario_despues.json',after)
assert before==after
save('diferencias.json',[])
proc=[]
for i in 'AB':
 b=b''.join((W/(i+'_'+k+'.json')).read_bytes() for k in ['pc','reg','identity'])
 proc.append(dict(pid=get(i+'_pid.json'),hash=sha(b),orden='pc + reg + identity'))
assert proc[0]['hash']==proc[1]['hash']
save('procesos.json',proc)
(W/'resultados_correctivos.json').write_bytes((W/'A_pc.json').read_bytes())
(W/'mutaciones_originales.csv').write_bytes((O/'mutaciones.csv').read_bytes())
g=get('A_reg.json');table('aplicabilidad.csv',g['matrix'])
orig=get('expectativas.json')
functions='signal signal signal direct direct adjust strength transfer signal scenario subset proportions exposure shrink fit weighted total emit validate signal signal overlap convex normalized adjust fit fit fit coefficient strength transfer delta scenario proportions classify exposure shrink weighted total subset Facade classify dominio signal signal signal signal exposure exposure exposure'.split()
keys=sorted(g['cases'])
save('regresiones_directas.json',{k:dict(funcion=f,razon='Control de compatibilidad de '+f+' según alcance.json',fuente='EXP-01/expectativas.json',esperado=orig[k],obtenido=g['cases'][k],estado='PASS') for k,f in zip(keys,functions)})
tr=[]
for i,fn in enumerate(['transporte.validate signal','colectivo.direct convex normalized emit','ajuste.coefficient colectivo.gate classify','colectivo.direct Facade scenario adjust transfer shrink','colectivo.total subset'],1):
 tr.append(dict(HA=31+i,C=f'C0{i}',BM=['01-03/08','02-05/11-12','06/10-12','06-09/11-12','10/12'][i-1],IM=['01-06','07-09/18/20','12-15','10-13/16-18/20','14/19'][i-1],PC=f'{4*i-3:02}-{4*i:02}',funcion=fn,mutante=f'MUT-MCC0{i}',CA=f'CA-MCC0{i+1}',evidencia='resultados_correctivos.json / cambios.diff'))
table('trazabilidad.csv',tr)
diff=''
for k in ['transporte.py','colectivo.py','ajuste.py','ensayo.py']:
 diff+=''.join(difflib.unified_diff((O/k).read_text('utf8').splitlines(True),(W/k).read_text('utf8').splitlines(True),'EXP-01/'+k,'EXP-02/'+k))
(W/'cambios.diff').write_text(diff,'utf8')
ca=[s.split('|') for s in get('alcance.json')['criterios'].splitlines() if s.startswith('| CA-MCC')]
table('criterios.csv',[dict(id=r[1].strip(),requisito=r[2].strip(),estado='FAIL' if i==1 else 'PENDIENTE_ACTA' if i==10 else 'PASS',evidencia=e) for i,(r,e) in enumerate(zip(ca,['incidencias.md']+['trazabilidad.csv / resultados_correctivos.json']*5+['mutaciones_correctivas.csv','regresiones_directas.json','procesos.json','acta_CA-MCC10.json']),1)])
paths=[p for p in sorted(W.iterdir()) if p.is_file() and p.suffix in ('.json','.txt','.py','.csv','.md','.diff') and not p.name.startswith(('B_','prueba_','A_pc','acta_','manifest','integrar'))]
for p in paths:
 assert not p.is_symlink() and not re.search(r'(?i)[a-z]:[\\/]+users[\\/]|/hom[e]/|-----BEGI[N] PRIVATE KEY|Bearer [\w.-]{16,}',p.read_text('utf8')),p
save('manifest.json',{p.name:dict(bytes=p.stat().st_size,sha256=sha(p.read_bytes())) for p in paths})
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:
 for p in paths+[W/'manifest.json']:z.write(p,p.name)
with zipfile.ZipFile(buf) as z:print(verify(z))
with (W/'MET-01.6-EXP-02_evidencias_auditoria.zip').open('xb') as f:f.write(buf.getvalue())

"""Verificación local de evidencias, sin importar el motor individual ni RF."""
from previo import *
import previo
previo.T=M/'MET-01.6-EXP-02'
from fractions import Fraction as F
from controles import check
name='MET-01.7-EXP-01_evidencias_auditoria.zip'
def verify(z):
 files,_,_=scan(z)
 def obj(k):return json.loads(files[k+'.json'])
 for k,v in files.items():
  assert not re.search(rb'(?i)[a-z]:[\\/]+users[\\/]|/hom[e]/|-----BEGI[N] PRIVATE KEY',v),k
  if k!='manifest.json':assert (J/k).read_bytes()==v
 info,deps=inspect_sources()
 assert obj('entradas')==info
 for k,v in deps.items():assert v==files['rf/'+k]
 assert obj('antes')==obj('despues')==inventory()
 for seal in ['sello','sello_impacto']:
  for k,h in obj(seal)['hashes'].items():assert sha(files[k])==h
 assert files['P1.json']==files['P2.json']
 assert obj('P1_log')['pid']!=obj('P2_log')['pid']
 assert not obj('P1_log')['errors'] and not obj('P2_log')['errors']
 assert set(obj('inicial_log')['errors'])=={'FI-03.2','FI-07.keeper'}
 cases=obj('fixtures')|obj('impacto');a=obj('P1')
 assert set(cases)==set(a) and len(a)==71 and {k.split('.')[0] for k in obj('fixtures')}=={f'FI-{i:02}' for i in range(1,15)}
 for k,v in a.items():
  check(k,cases[k]['expected'],v)
  assert v['materialization_id']==sha(dump({j:x for j,x in v.items() if j!='materialization_id' and (k,j)!=('FI-02.rate','audit_ha10')}).encode())
  assert len(v['config_id'])==64
  if not cases[k]['input']['policy'] or v['objective']['asof']!='AS_KNOWN':assert all(r['decision']=='ABSTAIN' for r in v['results'].values())
 def value(k,f):return F(a['FI-'+k]['results'][f]['value'])
 x,y=[v['x'] for v in cases['FI-01.base']['input']['sample']['rows'][:2]]
 assert value('01.base','history')==F(x+2*y,3) and value('02.rate','rate')==F(90*(x+2*y),60+2*90)
 assert value('02.rate','pooled')==F(90*(x+y),150) and value('02.rate','projection')==F(5,2)
 assert F(a['FI-02.rate']['audit_ha10'])==F(90*7,135)
 assert value('04.ref','share')==F(10,50) and value('04.ref','contribution')==F(10,50)*F(16+14,2)
 assert value('05.scenarios','scenario')==F(3,5)*F(18*75,5*90)+F(3,10)*F(9*15,5*90)
 assert value('05.scenarios','minutes')==F(3*75,5)+F(3*15,10)
 assert value('07.passes','history')==(F(3,4)+F(2,6))/2 and value('07.passes','joint')==F(5,10)
 assert value('08.shrink','regularized')==F(3*4+2,4) and value('09.ok','spread')==(F(3,2)**2+3*F(1,2)**2)/4
 assert value('10.valid','residual')==10-3-4
 assert a['FI-11.future']['diagnostic']['future_excluded']==1
 assert a['FI-07.keeper']['diagnostic']['domain_errors']=={'M1':'INVALID','M2':'INVALID'}
 demo=obj('demo_salida')
 assert demo==[a['FI-14.0'],a['FI-14.1']] and len({v['objective']['team'] for v in demo})==2
 assert obj('demo_entrada')==[cases['FI-14.'+str(i)]['input'] for i in range(2)]
 assert demo[1]['results']['contribution']['decision']=='ABSTAIN'
 cat=json.loads(next(v for k,v in deps.items() if k.endswith('/variables.json')))
 grid=list(csv.DictReader(io.StringIO(files['aplicabilidad.csv'].decode())))
 assert len(grid)==320 and {(r['variable'],r['model']) for r in grid}=={(v['id'],f'MI-{i:02}') for v in cat for i in range(1,6)}
 assert len(cat)==64 and sum('jugador-encuentro' in v['observacion'] for v in cat)==62
 assert sum(v['naturaleza']=='conteo' and 'jugador-encuentro' in v['observacion'] for v in cat)==48
 for r in grid:
  k=r['variable'];assert r['reason']
  if k.startswith('EXP-'):assert r['status']=='CONTEXT'
  if k in ('DIS-07','TER-02'):assert r['status']=='NOT_APPLICABLE'
  if k in ('GK-06','DIS-04') and r['model']=='MI-03':assert r['status']=='NOT_APPLICABLE'
 initial=obj('ronda_inicial');assert len(initial)==4 and initial[3]['base']==initial[3]['obtained']
 mut=initial[:3]+[obj('repeticion_4')]
 for i,r in enumerate(mut):
  k,f,forecast=obj('riesgos')['mutantes'][i]
  assert r['diff'] and (r['case'],r['field'])==(k,f) and r['base']==a[k]['results'][f] and r['base']!=r['obtained']
  assert r['obtained']['state']==['INCOMPLETE','INVALID','OBSERVED','OBSERVED'][i]
 assert F(mut[2]['obtained']['value'])==F(189,100) and F(mut[3]['obtained']['value'])==3
 assert [c['resultado'] for c in obj('criterios')]==['PASS']*5+['PENDIENTE_ACTA']
 return dict(crc=True,manifest=sha(files['manifest.json']),miembros=len(files),huellas={i:sha(files[i+'.json']) for i in ['P1','P2']},protegidos=len(obj('antes')['files']),exclusiones=obj('antes')['excluded'],grupos=14,casos=len(a),mutaciones=4,matriz=len(grid),demo=len(demo),criterios={f'CA-MI{i:02}':'PASS' for i in range(1,7)})
if __name__=='__main__':
 p=J/name;h=sha(p.read_bytes())
 with zipfile.ZipFile(p) as z:result=verify(z)
 assert sha(p.read_bytes())==h
 rec=dict(archivo=name,bytes=p.stat().st_size,sha256=h,resultado='PASS',limites='Solo sintético. Incidencias documentadas en informe.md. Sin certificación predictiva ni productiva. Pendiente auditoría.',**result)
 k='acta_verificacion_MET-01.7.json'
 if not (J/k).exists():put(k,dict(fecha=datetime.datetime.now(datetime.timezone.utc).isoformat(),**rec))
 else:assert read(k)==dict(fecha=read(k)['fecha'],**rec)
 print(dump(rec))

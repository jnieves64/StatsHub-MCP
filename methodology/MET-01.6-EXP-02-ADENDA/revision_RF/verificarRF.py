from local import *
from fractions import Fraction as F
import math,difflib
name='MET-01.6-EXP-02-ADENDA_RF_evidencias_auditoria.zip'
def diff(k):
 return ''.join(difflib.unified_diff((R/k).read_text('utf8').splitlines(True),(L/k).read_text('utf8').splitlines(True),'faseB/'+k,'RF/'+k))
def verify(z):
 files,_,_=scan(z)
 def obj(k):return json.loads(files[k+'.json'])
 for k,v in files.items():
  assert not re.search(rb'(?i)[a-z]:[\\/]+users[\\/]|/hom[e]/|-----BEGI[N] PRIVATE KEY',v)
  if '/' not in k and k!='manifest.json':assert (E/k).read_bytes()==v
 before=obj('antes')
 assert before==obj('despues')==protect()
 seal=obj('sello')
 for k,h in seal['instrumentos'].items():assert sha(files[k])==h
 assert seal['plantillas']==sha((W/'plan.json').read_bytes()) and seal['faseB']==sha((H/'A.json').read_bytes())
 assert seal['referencias']==obj('copia')
 live=hashes(L);assert live.keys()==obj('copia').keys()
 edits={k for k,v in live.items() if v!=obj('copia')[k]}
 assert edits=={'ajuste.py','colectivo.py'}
 for k in edits:
  assert files['motor/'+k]==(L/k).read_bytes() and files['diff/'+k+'.diff'].decode()==diff(k)
 for k,v in obj('copia').items():assert v==before['work'][k]
 assert files['P1.json']==files['P2.json']==files['A.json']
 assert files['P1reg.json']==files['P2reg.json']
 assert obj('reproducibilidad')['P1']==obj('reproducibilidad')['P2']==sha(files['P1.json']+files['P1reg.json'])
 base=obj('base');tests=obj('fixtures');a=obj('P1');reg=obj('P1reg')
 assert len(tests)==42 and a.keys()==tests.keys()==base.keys()
 for i in range(1,6):
  k='RF-0'+str(i);x=base[k]['direct']
  if i>3:assert x['exception']==('TypeError' if i==4 else 'ValueError')
  else:
   r=x['raw'];y=r['results'][3] if i==3 else r['auxiliary']
   assert y['decision'][0]=='EMIT' and math.isclose(F(y['value']),[2,.25,2][i-1],rel_tol=1e-8)
  assert tests[k]['expected']['state']==('INCOMPLETE' if i==2 else 'INVALID')
 for k,t in tests.items():
  r=a[k];raw=r['direct']['raw']
  assert raw==r['facade']['raw']==r['cache']['raw'] and r['cache']['memo']==[1,1] and not r['cache']['calls']
  assert raw['configuration']==base[k]['direct'].get('raw',raw)['configuration']
  assert sha(dump(raw['configuration']).encode())==raw['config_id']
  assert sha(dump({j:y for j,y in raw.items() if j!='materialization_id'}).encode())==raw['materialization_id']
  trained=t['template']=='FC15';v=raw['results'][3] if trained else raw['auxiliary'];goal=t['expected']
  assert v['state']==goal['state'] and v['decision'][0]==goal['decision'] and v['decision'][1]
  if goal['value']==None:
   assert v['value']==None and v['decision'][0]=='ABSTAIN'
   if trained:assert 'fit' not in r['direct']['calls']
   else:assert raw['aux']==goal['state']
  elif trained:
   assert math.isclose(v['value'],2.,rel_tol=1e-8,abs_tol=1e-9) and r['direct']['calls']==['fit']
   assert raw['detail']['training_result']==reg['rutas']['FC15']['helper']
  else:assert F(v['value'])==F(goal['value'])
  if 'helper' in r:assert r['helper']['raw']==(v['state'] if v['value']==None else v['value'])
  ref=reg['rutas'][t['template']]['direct']['results']
  for j,y in enumerate(raw['results']):
   if t['template']=='joint':
    if y['value']!=None:assert 0<=F(y['value'])<=1
    if set(t['changes'])&{'base','eligible'}:continue
   if trained and j==3:continue
   assert all(y[key]==ref[j][key] for key in ['decision','value','state','dependencies'])
 prior=read('A.json')
 assert reg['rutas']==prior['routes'] and len(reg['rutas'])==28
 assert len(reg['PC'])==33
 for k,v in reg['PC'].items():assert v==prior['pc'][k]['actual'],k
 mut=obj('detectores')
 assert len(mut)==len({r['id'] for r in mut})==11
 for i,r in enumerate(mut):
  x=r['observado'];assert r['diff'] and r['base']!=x
  if i in [3,4,8]:assert x['exception']==('TypeError' if i==3 else 'ValueError') and x['message'] and x['route']
  else:
   if type(x)==dict:assert x['decision'][0]=='EMIT';x=x['value']
   assert math.isclose(F(x),[2,.25,2,None,None,1.5,.5,10,None,13,26][i],rel_tol=1e-8)
 return dict(crc=True,miembros=len(files),manifest=sha(files['manifest.json']),protegidos=len(before['project']['files']),cambios=sorted(edits),contrastes=5,casos=len(a),regresiones=61,detectores=len(mut),huella=obj('reproducibilidad')['P1'],exclusiones=before['project']['excluded'])
if __name__=='__main__':
 p=E/name;h=sha(p.read_bytes())
 with zipfile.ZipFile(p) as z:checks=verify(z)
 assert sha(p.read_bytes())==h
 rec=dict(archivo=name,bytes=p.stat().st_size,sha256=h,verificacion='PASS',alcance='RF sintético local. Pendiente de auditoría independiente.',**checks)
 act='acta_verificacion_RF.json'
 if not (E/act).exists():write(act,dict(utc=stamp(),**rec))
 else:assert readrf(act)==dict(utc=readrf(act)['utc'],**rec)
 print(dump(rec))

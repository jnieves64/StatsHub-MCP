from soporte import *
from comparadorB import compare,equal,F,math
import difflib
zipname=W.name+'_evidencias_auditoria.zip'
def same(x,y,tol=False):
 if isinstance(y,list):return isinstance(x,list) and len(x)==len(y) and all(same(a,b,tol) for a,b in zip(x,y))
 if tol and type(x)==float:return math.isclose(x,float(F(y)),rel_tol=1e-8,abs_tol=1e-9)
 return equal(x,y) if type(y)!=float else x==y
def diff(k):
 return ''.join(difflib.unified_diff((W/'dos'/k).read_text('utf8').splitlines(True),(R/k).read_text('utf8').splitlines(True),'EXP-02/'+k,'ADENDA/'+k))
def verify(z):
 f,manifest,_=scan(z)
 def obj(k):return json.loads(f[k+'.json'])
 def old(k):return json.loads((W/'dos'/(k+'.json')).read_bytes())
 before=obj('antesB')
 assert before==obj('despuesB') and original()==before['faseA'] and inventory()==before['inventario']
 for k,v in obj('selloB')['archivos'].items():assert sha(f[k])==v
 assert obj('selloB')['fecha']<=obj('origen')['fecha']
 assert obj('origen')['copia']==get('fuentes.json')['refs']['dos']
 current=hashes(R);assert current.keys()==obj('origen')['copia'].keys()
 edits={k for k,v in current.items() if v!=obj('origen')['copia'][k]}
 assert edits=={'transporte.py','ajuste.py','colectivo.py'}
 for k in edits:
  assert sha(f['motor/'+k])==current[k] and f[k+'.diff'].decode()==diff(k)
 for k,v in f.items():
  assert not re.search(rb'(?i)[a-z]:[\\/]+users[\\/]|/hom[e]/|-----BEGI[N] PRIVATE KEY',v),k
  if '/' not in k and k!='manifest.json' and not k.endswith('.diff'):assert (H/k).read_bytes()==v
 for k in ['plan.json','sello.json','oraculo.py','custodia.py','lanzar.py','preacta_CA-AD01.json']:
  assert sha(f['faseA/'+k])==before['faseA'][k]
 assert f['historico/cambios.diff']==(T/'cambios.diff').read_bytes()
 assert f['historico/regresiones_conservadas.json']==(T/'regresiones_conservadas.json').read_bytes()
 assert f['A.json']==f['B.json'] and obj('A_pid')!=obj('B_pid')
 for i,v in zip('AB',obj('procesos')):assert sha(f[i+'.json'])==v['hash'] and v['pid']==obj(i+'_pid')
 a=obj('A');p=get('plan.json');routes=a['routes'];baseline=get('dos.json')['rows']
 assert routes.keys()==p['residuales'].keys()==baseline.keys() and len(routes)==28
 for k,r in routes.items():
  assert r['input']==baseline[k]['input']
  assert compare(k,p['residuales'][k],r,routes)==obj('resumen')[k]
  out=r['direct'];assert sha(dump({u:v for u,v in out.items() if u!='materialization_id'}).encode())==out['materialization_id']
  assert sha(dump(out['configuration']).encode())==out['config_id']
  for v in out['results']:
   if v['state'] not in ('OBSERVED','ZERO'):assert v['value']==None and v['decision'][0]=='ABSTAIN'
   else:assert F(v['value'])>=0
 assert routes['FC15']['helper']['link']=='log' and routes['FC15']['helper']['offset']==[1,2]
 assert routes['PT09']['helper']=='INVALID' and routes['externo']['calls']['direct']==['coefficient']
 assert F(routes['externo']['helper'][0])==(3*15+F(16*14,12))/4 and F(routes['externo']['helper'][1])==F(121,48)
 pc=old('expectativas_correctivas')
 assert a['pc'].keys()==pc.keys() and len(pc)==172
 for k,e in pc.items():
  r=a['pc'][k];x=r['actual']
  if 'ref' in r:assert p['residuales'][r['ref']]['id']==k and x==obj('resumen')[r['ref']]
  assert x['state']==e['state'] and same(x['value'],e['value'],e['compare']!='exacto') and x['decision'][0]==e['decision'],k
 assert all('PC-MC'+k in pc for k in p['adversarios'])
 assert a['matrix']==old('A_reg')['matrix'] and len({(x['variable'],x['modelo']) for x in a['matrix']})==384
 skip=set('FC-07 FC-13 PT-MC12 PT-MC14 PT-MC15 PT-MC18 RG-MC01 RG-MC06 RG-MC07 RG-MC08'.split())
 assert set(a['reg'])==set(old('regresiones_directas'))-skip
 ex=old('expectativas')
 for k,x in a['reg'].items():assert same(x,ex[k],k in ['FC-15','PT-MC08','PT-MC10','PT-MC11']),k
 mut=obj('mutacionesB')
 assert len(mut)==len({r['id'] for r in mut})==12
 for i,r in enumerate(mut):
  assert r['diff'] and r['base']!=r['error']
  if i<6:assert r['id']==f'MUT-AD{i+1:02}' and r['detector']==['AC-01','AC-02a','AC-03a','AC-04','AC-05','AC-06'][i]
  if 3<=i<=5:
   assert r['base']['state']=='INVALID'
   for v in r['error'].values():assert v['exception']==('TypeError' if i==3 else 'ValueError') and v['message'] and v['route']
  else:assert equal(r['error'],['3/2',.5,10,None,None,None,4,1.5,26,'INVALID','33/2',15][i])
 assert list(obj('criterios').values())==['APROBADO_CON_SALVEDADES']+['PASS']*6+['PENDIENTE_ACTA']
 return dict(crc=True,miembros=len(f),manifest=sha(f['manifest.json']),protegidos=len(before['inventario']['files']),cambios=sorted(edits),rutas=len(routes),primarias=len(p['primarios']),historicos=722,pc=len(pc),regresiones=len(a['reg']),mutantes_nuevos=6,anteriores=6,matriz=384,procesos=2,huella=sha(f['A.json']),preacta=sha(f['faseA/preacta_CA-AD01.json']))
if __name__=='__main__':
 path=H/zipname;h=sha(path.read_bytes())
 with zipfile.ZipFile(path) as z:checks=verify(z)
 assert sha(path.read_bytes())==h
 data=dict(archivo=path.name,sha256=h,bytes=path.stat().st_size,criterio='CA-AD08',resultado='PASS',**checks)
 k='acta_CA-AD08.json'
 if not (H/k).exists():put(k,dict(utc=stamp(),**data))
 else:assert read(k)==dict(utc=read(k)['utc'],**data)
 print(dump(data))

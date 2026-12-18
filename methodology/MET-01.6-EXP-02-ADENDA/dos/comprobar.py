from pre import *
from plan import build
from fractions import Fraction as F
import math
def same(x,y,approx=False):
 if type(y)==list:return type(x)==list and len(x)==len(y) and all(same(i,j,approx) for i,j in zip(x,y))
 if type(y)==bool or type(x)==bool:return type(x)==type(y) and x==y
 try:
  a,b=F(x),F(y)
  if approx and type(x)==float:return math.isclose(float(a),float(b),abs_tol=1e-9,rel_tol=1e-8)
  return a==b
 except (ValueError,TypeError):return x==y
def verify(z):
 files,man,_=scan(z)
 def get(k):return json.loads(files[k+'.json'])
 def tab(k):return list(csv.DictReader(io.StringIO(files[k+'.csv'].decode())))
 assert get('entradas')==info()
 assert get('inventario_antes')==get('inventario_despues')==inventory()
 assert get('diferencias')==[]
 for k,h in get('sello_oraculos')['hashes'].items():assert sha(files[k])==h
 with zipfile.ZipFile(O/'MET-01.6_evidencias_auditoria.zip') as archive:
  old,_,_=scan(archive)
 act=json.loads((O/'acta_CA-MC12.json').read_bytes())
 assert act['checks']['manifest']==sha(old['manifest.json']) and act['estado']=='PASS'
 assert act['sha256']==sha((O/act['archivo']).read_bytes()) and act['bytes']==(O/act['archivo']).stat().st_size
 assert old['regresiones_conservadas.json']==files['regresiones_conservadas.json']
 hist=get('regresiones_conservadas')
 assert len({(v['suite'],v['grupo'],v['caso']) for v in hist})==len(hist)==722 and all(v['estado']=='PASS' and 'esperado' in v and 'obtenido' in v for v in hist)
 assert files['expectativas.json']==old['expectativas.json'] and files['fixtures.json']==old['fixtures.json']
 assert files['mutaciones_originales.csv']==old['mutaciones.csv']
 base=get('baseline');extra=get('baseline_extra')
 assert len(base)==22 and F(extra['PC-MC03.4-1'])==4 and get('baseline_rutas')['06.(0, None, 12)']=='NOT_APPLICABLE'
 assert [base[k]['copia'] for k in ['PC-MC01.emptyteam game season','PC-MC05.missing1','PC-MC10.eta3','PC-MC13.1True','PC-MC19.1']]==['VALID','INCOMPLETE',1.5,3,[26,None]]
 fx,ex=build()
 assert json.loads(dump(fx))==get('fixtures_correctivos') and json.loads(dump(ex))==get('expectativas_correctivas')
 a=get('resultados_correctivos')
 assert set(a)==set(ex) and len(a)==172 and len({k[:7] for k in a})==20
 for k,r in a.items():
  e=ex[k];v=r['actual'];t=r['trace'];j=fx[k]['model']
  assert r['expected']==json.loads(dump(e)) and r['status']=='PASS' and r['routes']==['direct','Facade','cache']
  assert v['state']==e['state'] and v['decision'][0]==e['decision'] and v['decision'][1] and same(v['value'],e['value'],j==4),k
  if type(t)==str:assert t in ['INVALID','INCOMPLETE'] and v['state']==t;continue
  assert t['config_id']==sha(dump(t['configuration']).encode())
  assert t['materialization_id']==sha(dump({x:y for x,y in t.items() if x!='materialization_id'}).encode())
  assert v==(t['results'][j-1] if j else t['auxiliary'])
  assert [x['model_id'] for x in t['results']]==[f'CM-{i:02}' for i in range(1,7)]
  cfg=t['configuration'];alpha=cfg['alpha'];q=cfg['settings']
  deps=[['P'],['P'] if alpha==1 else ['C'] if alpha==0 else ['P','C'],['P','C','b'],['eta','exposure','source'],(['CM-01'] if q['mass'] else [])+(['b'] if q['k'] else []),[s for s,w in zip(['CM-02','CM-03'],q['weights']) if F(w)]]
  for d,x in zip(deps,t['results']):
   assert d==x['dependencies'] and not set(d)&set(x['inactive']) and x['cause'] and x['decision'][1]
   if x['value']==None:assert x['decision'][0]=='ABSTAIN' and x['state'] in ('INCOMPLETE','INVALID','NOT_APPLICABLE')
   else:
    assert F(x['value'])>=0 and x['state']==('ZERO' if not F(x['value']) else 'OBSERVED')
    if x['decision'][0]=='EMIT':assert type(cfg['minimum'])==int and 0<=cfg['minimum']<=x['n']
  if k.startswith('PC-MC04.') and v['value']!=None:
   for s in ['weights','coverage','sets']:assert t['signals']['P'][s]==a['PC-MC04.original']['trace']['signals']['P'][s]
  if k.startswith('PC-MC08.'):assert t['signals']['P']['coverage'][4]['valor']=='1/2'
  if k.startswith('PC-MC09.') and 'joint' not in k:assert all(x['value']==None for x in t['results'])
  if k.startswith('PC-MC13.'):
   y=F(16*14,12);b=F(16+14,2);u=(3*b+y)/4
   assert u==F(191,12) and F(t['detail']['dispersion'])==(3*(b-u)**2+(y-u)**2)/4==F(121,48)
   assert same([x['value'] for x in t['results']],[16,b,y,math.exp(math.log(2)) if q['eta'] else None,15,u],True)
 assert same(a['PC-MC09.joint']['trace']['detail']['pairs']['means'],[F(3,4),F(5,8)])
 assert same(a['PC-MC14.ok']['trace']['aux'],[(3*12+16)//4,(3+9)//4])
 assert same(a['PC-MC10.eta1']['actual']['value'],1/(1+math.exp(0)),True)
 assert same(a['PC-MC20.ok']['trace']['aux'],[16+10,None])
 assert a['PC-MC16.cycle']['actual']['state']=='INVALID'
 for name,want in [('mutaciones_correctivas',[['OBSERVED',4,'EMIT'],['INCOMPLETE',None,'ABSTAIN'],1.5,['OBSERVED',13,'EMIT'],['OBSERVED',26,'EMIT']]),('mutaciones_anteriores',['INVALID',224,F(33,2),['ZERO',0]])]:
  rows=tab(name);assert len(rows)==len(want)==len({r['id'] for r in rows})
  for r,b in zip(rows,want):
   assert r['diff'] and same(json.loads(r['mutado']),b) and not same(json.loads(r['original']),b) and r['estado']=='PASS'
   if name.endswith('correctivas'):
    v=a[r['detector']]['actual']
    assert same(json.loads(r['original']),[v['state'],v['value'],v['decision'][0]] if type(b)==list else 'INVALID')
 reg=get('regresiones_directas');expected=get('expectativas')
 assert set(reg)==set(json.loads(old['A.json'])['results']) and len(reg)==50
 for k,r in reg.items():
  assert r['esperado']==expected[k] and r['estado']=='PASS' and same(r['obtenido'],expected[k],k in ('FC-15','PT-MC08','PT-MC10','PT-MC11')),k
 grid=tab('aplicabilidad')
 assert grid==list(csv.DictReader(io.StringIO(old['aplicabilidad.csv'].decode()))) and len({(r['variable'],r['modelo']) for r in grid})==384
 assert same(reg['PT-MC24']['obtenido'],[384,54,10,48,60,3,True])
 proc=get('procesos');assert len({v['pid'] for v in proc})==len(proc)==2
 for v in proc:
  assert v['hash']==sha(b''.join(files[k] for k in ['resultados_correctivos.json','A_reg.json','A_identity.json']))
 assert len(set(get('A_identity')))==3
 assert get('A_reg')['cases']=={k:v['obtenido'] for k,v in reg.items()}
 for f in get('A_reg')['fits']:
  x=f['result']
  if type(x)==dict:assert x['converged'] and x['gradient']<=1e-8
 ca=tab('criterios')
 assert [r['estado'] for r in ca]==['FAIL']+['PASS']*8+['PENDIENTE_ACTA'] and len(tab('trazabilidad'))==5
 return dict(crc=True,manifest=sha(files['manifest.json']),miembros=len(files),historia=len(hist),variantes=len(a),directas=len(reg),procesos=2,matriz=len(grid),mutaciones=[5,4],integridad=len(get('inventario_antes')['files']),salvedad='CA-MCC01 secuencia parcial de baseline PC-MC03')
if __name__=='__main__':
 p=W/'MET-01.6-EXP-02_evidencias_auditoria.zip';act=W/'acta_CA-MCC10.json'
 h=sha(p.read_bytes())
 with zipfile.ZipFile(p) as z:checks=verify(z)
 assert sha(p.read_bytes())==h
 data=dict(archivo=p.name,bytes=p.stat().st_size,sha256=h,criterio='CA-MCC10',resultado='PASS',**checks)
 if not act.exists():
  with act.open('x',encoding='utf8') as f:f.write(dump(dict(utc=stamp(),**data)))
 else:assert json.loads(act.read_bytes())|data==json.loads(act.read_bytes())
 print(dump(data))

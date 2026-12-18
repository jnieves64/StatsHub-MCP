from comparar import *
from copy import deepcopy
def evaluate(plan,first,second):
 a=first['rows'];b=second['rows']
 p=deepcopy(plan);subset=dict(b)
 for k in ['FC15','PT09','externo','joint']:
  p['residuales'].pop(k);subset.pop(k)
 summary=check(p,a,subset)
 for k in ['externo','joint']:
  r=b[k];h=r['helper']['raw'];out=r['direct']['raw']
  assert out==r['facade']['raw']==r['cache']['raw'] and not r['cache']['calls']
  if k=='externo':
   assert equal(h,['191/12','121/48']) and equal(out['detail']['dispersion'],'121/48')
   assert equal([m['value'] for m in out['results']],[16,15,'56/3',2.,15,'191/12'])
   v=out['results'][5]
  else:
   assert equal(h['means'],['3/4','5/8'])
   v=out['results'][0]
  assert equal(v['value'],plan['residuales'][k]['baseline']) and v['decision'][0]=='EMIT' and v['state']=='OBSERVED'
  summary[k]=dict(helper=h,integrado=v)
 assert set(b)==set(plan['residuales']) and len(b)==28
 assert [a[k]['api']['raw'] if isinstance(a[k]['api']['raw'],str) else a[k]['api']['raw']['results'][1]['state'] for k in ('06.(0, None, 12)','07.0')]==['NOT_APPLICABLE']*2
 for k in ['FC15','PT09']:
  r=b[k];v=r['helper']['raw']
  assert r['helper']['calls']==['fit'] and r['input'][2]['cfg']['training']==plan['residuales'][k]['changes']['training']
  assert r['direct']['raw']==r['facade']['raw']==r['cache']['raw']
  assert r['direct']['calls']==r['facade']['calls']==['coefficient']
  assert r['cache']['calls']==[] and len(set(r['cache']['memo']))==1
  out=r['direct']['raw'];m=out['results'][3]
  assert out['detail']['method']=='parámetros externos' and m['value']==None and m['state']=='INCOMPLETE' and m['decision'][0]=='ABSTAIN'
  assert out['materialization_id']!=b['externo']['direct']['raw']['materialization_id']
  if k=='FC15':
   assert v['rank']==1 and v['converged'] and 0<=v['gradient']<=1e-8 and equal(v['beta'][0],math.log(2)) and equal(v['means'],[2.,4.]) and equal(math.exp(v['beta'][0]),2.)
  else:assert v=='INVALID'
  summary[k]=dict(helper=v,integrado=m,metodo=out['detail']['method'],llamadas={s:r[s]['calls'] for s in ['direct','facade','cache']})
 for k in plan['primarios']:
  if k in ['AC-04','AC-05','AC-06']:continue
  assert b[k]['cache']['calls']==[] and b[k]['facade']['calls']==['coefficient']
 assert len(plan['primarios'])==9
 return dict(primarios=plan['primarios'],adversarios=sorted(plan['adversarios']),controles=plan['controles'],detalle=summary,estado='REPRODUCIDO_CON_SALVEDAD',incidencia='comparar.py línea 29 exige coefficient incluso en un acierto de caché. Aserción original fallida conservada. Además, el comparador reutiliza una proyección escalar del helper entre rutas. Falló línea 40 en externo. Verificación independiente de FC15, PT09, externo y joint sin cambiar oráculos.')
def verify(z):
 files,_,_=scan(z)
 def obj(k):return json.loads(files[k+'.json'])
 for k,v in files.items():
  assert cfile(k)==v and cfile(k) is not None
  assert Path(k).name==k and not re.search(rb'(?i)[a-z]:[\\/]+users[\\/]|/hom[e]/|-----BEGI[N] PRIVATE KEY',v)
 docs,data=sources()
 assert data==obj('fuentes') and refs()==data['refs']
 assert obj('antes')==obj('despues')==inventory()
 seal=obj('sello')
 assert seal['referencias']==sha(dump(refs()).encode())
 for k,h in seal['hashes'].items():assert sha(files[k])==h
 for k in ['uno','dos']:
  assert obj(k)['sello']==sha(files['sello.json']) and seal['utc']<=obj(k)['inicio']<=obj(k)['fin']
 assert obj('plan')==buildA()
 assert evaluate(obj('plan'),obj('uno'),obj('dos'))==obj('cobertura')
 for k in ['baseline','baseline_extra','baseline_rutas']:assert files[k+'.json']==docs['dos'][k+'.json']
 return dict(sello=sha(files['sello.json']),fecha_sello=seal['utc'],manifest=sha(files['manifest.json']),miembros=len(files),crc=True,referencias={i:sha(dump(r).encode()) for i,r in refs().items()},inventario=sha(files['antes.json']),protegidos=len(obj('antes')['files']),exclusiones=obj('antes')['excluded'],trabajo='vacío',historicos=722,**{k:obj('cobertura')[k] for k in ['primarios','adversarios','controles','incidencia']},rutas={k:list(v) for k,v in obj('uno')['rows'].items()},residuales={k:list(v)[1:] for k,v in obj('dos')['rows'].items()},CM04='Ajuste aislado confirmado, ruta integrada ausente',integridad='PASS',faseA='REPRODUCIDO_CON_SALVEDAD',CA_AD01='PENDIENTE de revisión y autorización',faseB='NO AUTORIZADA')
def cfile(k):return (W/k).read_bytes()
if __name__=='__main__':
 p=W/(W.name+'_preedicion.zip');act=W/'preacta_CA-AD01.json'
 h=sha(p.read_bytes())
 with zipfile.ZipFile(p) as z:rec=dict(archivo=p.name,bytes=p.stat().st_size,sha256=h,**verify(z))
 assert sha(p.read_bytes())==h
 if not act.exists():
  with act.open('x',encoding='utf8') as f:f.write(dump(dict(fecha=stamp(),**rec)))
 else:assert get(act.name)==dict(fecha=get(act.name)['fecha'],**rec)
 print(h,rec['miembros'],rec['integridad'])

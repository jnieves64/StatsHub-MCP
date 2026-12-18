from motor import *
from datetime import date,timedelta
from api4 import Universe
links={'OFF-02':'OFF-01','OFF-03':'OFF-01','OFF-04':'OFF-01','OFF-08':'OFF-01','DIS-02':'DIS-01','DIS-03':'DIS-01','DIS-06':'DIS-05','DIS-10':'DIS-09','DEF-02':'DEF-01','DEF-08':'DEF-07','DEF-10':'DEF-09','GK-01':'GK-03','GK-05':'GK-04','EXP-01':'horizonte'}
def cell(k,d):
 c=cat[k];kind=c['naturaleza'];count=kind=='conteo'
 cand=['EXP-01',links.get(k,'oportunidades acreditadas'),links.get(k,'acciones vinculadas'),'posesiones del tramo','magnitud original'][d-1]
 status=NA;why='sin contrato de producción aditiva para esta normalización'
 if d==5:status='APPLICABLE';why='preservación sin división'
 elif d==1 and count:
  status='APPLICABLE' if 'jugador-encuentro' in c['observacion'] else 'CONDITIONAL'
  why='minutos del sujeto y segmento correspondientes'
 elif count or kind=='modelo' or k=='EXP-01' and d==2:
  status='CONDITIONAL';why='acreditar relación y ámbito exacto de '+cand+(' y modelo común' if kind=='modelo' else '')
 return dict(id=k,version=c['version'],naturaleza=kind,unidad=c['unidad'],de=f'DE-{d:02}',clase=status,candidato=cand,razon=c['nombre']+' / '+why,condiciones=c['agregacion']+' | '+why,cd='CD01–08')
def apply(k,d,x,y,ref,ctx):
 if k not in cat or type(d)!=int or not 1<=d<=5:return B
 r=cell(k,d)
 if r['clase']==NA:return NA
 fields=('entity','period','mode','unit','scope','version')
 if any(not ref.get(a) or not ctx.get(a) for a in fields) or not ctx.get('available') or not ref.get('cut'):return I
 if any(ctx[a]!=ref[a] for a in fields) or ctx.get('aggregate') is not True:return B
 if not m.marco.domain(r['naturaleza'],x) or ref['unit'] not in cat[k]['observacion'] or ref['version']!=r['version'] or ref['period'] not in cat[k]['periodos']:return B
 try:
  if m.utc(ctx['available'])>m.utc(ref['cut']):return B
 except (TypeError,ValueError):return B
 if d==5:return x
 if not ctx.get('denominator') or not ctx.get('evidence') or y is None:return I
 if ctx['denominator']!=r['candidato'] or ctx.get('dimension')!=['min','opportunity','action','context'][d-1] or not num(y):return B
 if r['clase']=='CONDITIONAL' and ctx.get('proof') is not True:return I
 if d in (2,3) and k in links:
  if links[k] in cat and not m.marco.domain(cat[links[k]]['naturaleza'],y):return B
  if x>y:return B
 if y==0:
  if ctx.get('precision','exact')!='exact':return I
  return B if x else NA
 return div((90 if d==1 else 1)*F(x),y)
def integrated(rows,expected,player='J',team='E',var='OFF-01',cut='2026-12-31T00:00Z'):
 try:return _integrated(rows,expected,player,team,var,m.utc(cut))
 except (TypeError,ValueError,KeyError,IndexError) as e:return I if str(e)==I else B
def _integrated(rows,expected,player,team,var,cut):
 if not rows or expected is None:return I
 if len(set(expected))!=len(expected):return B
 data=[];frames=set()
 for r in rows:
  # Descartar evidencia fuera del corte antes de validar su marco.
  if r.get('available') and m.utc(r['available'])>cut:continue
  if r.get('end') and m.utc(r['end'])>=cut:continue
  if any(r.get(k)==None for k in ('id','revision','source','available','end','frame_time')):return I
  if r['id'] not in expected or type(r['revision'])!=int:return B
  for key,value in dict(player=player,team=team,var=var,period='REG',mode='original',contract='1.0').items():
   if r.get(key,value)!=value:return B
  frames.add(m.utc(r['frame_time']))
  end=m.utc(r['end']);av=m.utc(r['available'])
  meta={}
  for field in ('t','tstate','precision','unit','conv','w','z','role'):
   if field not in r:continue
   key={'w':'weight','z':'participation','role':'role'}.get(field,'time')
   stamp=r.get(key+'_available',av)
   if field in ('unit','conv','precision'):
    specific=r.get(field+'_available',av)
    stamp=max(m.utc(stamp),m.utc(specific)) if stamp and specific else None
   if stamp:meta['minutes' if field=='t' else field]=[r[field],m.utc(stamp)]
  # Conservar la evidencia original de la revisión y separar el perfil operativo.
  meta['raw_x']=[r['x'],av]
  meta['raw_state']=[r['xstate'],av]
  z,when=meta.get('z',(None,None))
  played=when is not None and m.utc(when)<=cut and z in ('S','B')
  value=r['x'] if played else None
  status=r['xstate'] if played else (B if r['x'] not in (None,0) and when and m.utc(when)<=cut and z in ('U','N') else 'NULL')
  if 'minutes' in meta:
   meta['raw_duration']=meta.pop('minutes')
   if played and all(meta.get(k,[None])[0]==v for k,v in [('unit','min'),('conv','nominal')]):
    meta['minutes']=[r['t'],max(meta[k][1] for k in ('raw_duration','unit','conv','z'))]
  data.append(m.obs(r['id'],value,end,avail=av,rev=str(r['revision']),order=r['revision'],source=r['source'],entity=player,var=var,state=status,meta=meta))
 if not data:return I
 if len(frames)!=1:return B
 c=m.cfg(entity=player,var=var,axis='MATCH',axis_unit='posición',cut=cut,frame_time=frames.pop())
 universe=Universe.build(data,expected,c)
 effective=m.json.loads(universe.payload)['data']
 weights={i:r['meta']['w'] for i,r in effective.items() if r['valid'] and r['meta'].get('w')!=None}
 partial=len(weights)!=sum(r['valid'] for r in effective.values())
 if not partial and weights:c.update(weight='generic',factors=[weights],factor_time=max(effective[i]['known']['w'] for i in weights))
 s=universe.materialize(c)
 if partial:
  s['perfil']['ponderacion_externa']=I
  for key in ['ED-02.04']:
   if key in s['perfil']['procedimientos']:s['perfil']['procedimientos'][key].update(estado=I,valor=I)
 selected=[]
 for i in s['sets']['S']:
  v=s['selected'][i];a=v['meta']
  selected.append(row(i,a.get('z','Q'),a['raw_x'],a.get('raw_duration'),a.get('w'),a.get('precision','unknown'),a.get('unit'),xstate=a['raw_state'],tstate=a.get('tstate','ABSENT'),source=v['source'],revision=v['order'],available=v['avail'],end=v['end'],known=v['known'],role=a.get('role'),conv=a.get('conv'),period=v['period']))
 g=estimate(selected,expected,var=var,convention='nominal')
 if not isinstance(g,dict):return g
 # La convención solicitada pertenece al estimando.
 g['exposure_issues']={r['id']:{k:('INCOMPLETE' if r[k] is None else 'INVALID') for k,wanted in [('unit','min'),('conv','nominal')] if r[k]!=wanted} for r in selected if r['z'] in ('S','B') and (r['unit']!='min' or r['conv']!='nominal')}
 if set(s['perfil']['cobertura']['conjuntos'][2])!=set(g['valid']):return B
 s['perfil']['contradictions']=g['contradictions']
 cfg=dict(player=player,team=team,variable=var,period=c['period'],mode=c['mode'],contract=c['contract'],sample_config=s['config_id'],version='1.0.0',convention=['nominal'],cut=cut)
 outputs=[]
 for i,(value,status) in enumerate(zip(g['es'],g['states']),1):
  conf=cfg|dict(type=f'ES-{i:02}',scale=90 if i>=4 else 1,unit=['eventos','eventos/aparición','eventos/oportunidad'] [i-1] if i<4 else 'eventos/90 min',denominator=['ninguno','apariciones','oportunidades','tasas','min','min ponderados'][i-1])
  outputs.append(dict(config=conf,hc=m.hid(conf),hm=m.hid([conf,s['sample_id'],g]),value=value,status=status))
 return dict(sample=s['sample_id'],profile=s['perfil'],outputs=outputs,diagnostics=g)

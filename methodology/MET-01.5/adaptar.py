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
 r=cell(k,d)
 if r['clase']==NA:return NA
 if not m.marco.domain(r['naturaleza'],x) or ref['unit'] not in cat[k]['observacion']:return B
 if any(ctx.get(i)!=ref[i] for i in ('entity','period','mode','unit','scope','version')) or not ctx['aggregate'] or ctx['available']>ref['cut'] or ref['version']!=r['version']:return B
 if d==5:return x
 if ctx['dimension']!=['min','opportunity','action','context'][d-1] or not num(y):return B
 if r['clase']=='CONDITIONAL' and not ctx.get('proof'):return I
 if d in (2,3) and ctx.get('success') and x>y:return B
 return div((90 if d==1 else 1)*F(x),y)
def integrated(rows,expected,player='J',team='E',var='OFF-01',cut='2026-12-31T00:00Z'):
 ids={k:i for i,k in enumerate(expected)}
 if len(ids)!=len(expected):return B
 data=[];weights={};index=0
 for r in sorted(rows,key=lambda r:ids[r['id']]):
  i=r['id'];played=r['z'] in ('S','B')
  end=r.get('end',str(date(2026,1,1)+timedelta(days=ids[i]))+'T00:00Z')
  data.append(m.obs(i,r['x'],end,avail=max(end,r['available']),rev=str(r['revision']),entity=player,var=var,state=r['xstate'],appearance=index if played else None,meta={'minutes':[r['t'],end],'team':[team,end],'z':[r['z'],end]}))
  if played:index+=1
  if valid(r):weights[i]=r['w']
 c=m.cfg(entity=player,var=var,axis='MATCH',axis_unit='posición',cut=cut,weight='generic',factors=[weights],factor_time=cut)
 s=Universe.build(data,expected,c).materialize(c)
 byid={r['id']:r for r in rows}
 selected=[byid[i].copy() for i in s['sets']['S']]
 raw=dict(zip(s['sets']['VS'],s['weights']['raw'],strict=True))
 for r in selected:
  if valid(r):r['w']=raw[r['id']]
 g=estimate(selected,expected,var=var)
 if not isinstance(g,dict):return g
 cfg=dict(player=player,team=team,variable=var,period=c['period'],mode=c['mode'],contract=c['contract'],sample_config=s['config_id'],version='1.0.0',convention=sorted(set(r['conv'] for r in selected)),cut=cut)
 outputs=[]
 for i,(value,status) in enumerate(zip(g['es'],g['states']),1):
  conf=cfg|dict(type=f'ES-{i:02}',scale=90 if i>=4 else 1,unit=['eventos','eventos/aparición','eventos/oportunidad'] [i-1] if i<4 else 'eventos/90 min',denominator=['ninguno','apariciones','oportunidades','tasas','min','min ponderados'][i-1])
  outputs.append(dict(config=conf,hc=m.hid(conf),hm=m.hid([conf,s['sample_id'],g]),value=value,status=status))
 return dict(sample=s['sample_id'],profile=s['perfil'],outputs=outputs,diagnostics=g)

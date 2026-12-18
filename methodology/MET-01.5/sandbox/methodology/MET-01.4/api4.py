"""Fachada de validación y caché. Solo admite entradas sintéticas."""
from motor4 import *
from dataclasses import dataclass
from datetime import date
from series import slope,ac
@dataclass(frozen=True)
class Universe:
 payload:bytes
 fingerprint:str
 @classmethod
 def build(cls,rows,frame,c):
  # Se consume una copia para impedir que el llamador modifique la instantánea.
  c=config(c)
  require(c['asof']!='RETROSPECTIVE' or bool(c.get('extract')),INC)
  if frame is not None:
   require(bool(c.get('frame_time')),INC)
   frame=list(frame)
  for row in rows:
   require(row['id'] and row['entity'] and row['rev'] and row['source'])
   require(row['f1'] in (Y,N,U))
   require(row.get('end'),INC)
   require(all(isinstance(z,(tuple,list)) and len(z)==2 for z in row.get('meta',{}).values()))
  data=universe(rows,frame,c)
  if frame is not None:
   available=[k for k in frame if k in data['data']]
   require([data['data'][k]['end'] for k in available]==sorted(data['data'][k]['end'] for k in available))
  data['orden']=list(data['data'])
  blob=canon(data)
  return cls(blob,sha(blob))
 def materialize(self,c):
  require(self.fingerprint==sha(self.payload))
  return deepcopy(_cached(self.fingerprint,self.payload,canon(config(c))))
@lru_cache(64)
def _cached(fingerprint,payload,options):
 u=json.loads(payload)
 u['data']={i:u['data'][i] for i in u.pop('orden')}
 c=json.loads(options)
 if c.get('n') is not None:require(type(c['n'])==int and c['n']>0)
 require(c.get('version')=='1.0.0' and c.get('objective') and c.get('reason'))
 if c['window']=='ALL':require(c.get('start') and c['start']<c['cut'])
 if c['window']=='SEASON':require(c.get('season') and c['start']<c['until'])
 if c['weight']=='DAY' and 'anchor' in c:require(c['anchor']<=c['cut'])
 if c['weight'] in ('context','role','generic','product','mix'):
  require(c.get('factor_time') is not None,INC)
  require(utc(c['factor_time'])<=c.get('extract',c['cut']) if c['asof']=='RETROSPECTIVE' else utc(c['factor_time'])<=c['cut'],INC)
  if c.get('factor_time'):c['factor_time']=utc(c['factor_time'])
  for column in c['factors']:
   require(set(column)<=set(u['data']))
 if c['weight']=='APPEARANCE' and (u['tie'] or u['frame'] is None or set(u['frame'])!=set(u['data'])):raise ValueError(INC)
 if c['axis']=='APPEARANCE' and (u['frame'] is None or set(u['frame'])!=set(u['data'])) and c['window']!='EXPECTED' and not c.get('positions'):c['positions']=None
 require(c.get('axis_unit'),INC)
 if c.get('positions') and all(type(i)==int for i in c['positions']):require(max(c['positions'])-min(c['positions'])<1000000)
 s=sample(u,c)
 ax=s['axis']
 if ax['estado']==OK:
  pos=ax['posiciones']
  require(not pos or pos[-1]-pos[0]<1000000)
  if c['axis']=='CALENDAR':
   require(c['axis_unit']=='DAY')
   days=[(p,date.fromisoformat(s['selected'][i]['end'][:10]).toordinal()) for p,i in zip(pos,s['window']) if i in s['selected']]
   require(len({p-d for p,d in days})<=1)
 profile=integrate(s)
 require(profile['estado']==OK,profile['estado'])
 if ax['estado']==OK and c['axis'] in ('MATCH','CALENDAR') and s['sets']['VS']==s['window'] and prior.contracts[c['var']]['naturaleza'] not in ('categoría','instante'):
  x=[s['selected'][i]['value'] for i in s['window']]
  t=ax['posiciones']
  for k,value in [('ED-08.07',slope(x,t)),('ED-08.08',ac(x,t,1,'calendario',c['axis_unit']) if len(t)>1 else NA)]:
   if k in profile['seleccion']:
    profile['procedimientos'][k].update(valor=value,estado=prior.state(value),unidad_eje=c['axis_unit'])
 elif ax['estado']==OK and len(ax['medias'])!=len(ax['posiciones']) and c['axis']=='APPEARANCE':
  # No usar índices comprimidos en el perfil legado.
  for k in profile['seleccion']:
   if k.startswith('ED-08') or k in ('ED-06.07','DG-07','DG-08'):
    prior.results(profile)[k].update(estado=INC,valor=INC)
 for k in ('DG-07','DG-08'):
  if k in profile['seleccion'] and profile['diagnosticos'][k]['estado']==INC:
   profile['diagnosticos'][k]['estado_diagnostico']=INC
 return s|dict(perfil=profile,universo_id=fingerprint)
def evaluate(rows,frame,c):
 try:return dict(estado=OK,sample=Universe.build(rows,frame,c).materialize(c))
 except (ValueError,KeyError,TypeError,ArithmeticError,IndexError) as ex:
  return dict(estado=str(ex) if str(ex) in (INC,NA,'INCOMPATIBLE') else BAD,motivo=str(ex))

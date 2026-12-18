from api4 import *
from api4 import _cached
from itertools import product
import itertools
def day(i):return f'2026-01-{i:02}T00:00Z'
def rows(vals):return [obs(j,v,day(j)) for j,v in enumerate(vals,1)]
def run():
 a=rows([2,None,4,0,6]);frame=list('12345');cfg0=cfg(profile='FULL')
 frozen=Universe.build(a,frame,cfg0)
 p=frozen.materialize(cfg0)
 assert p['axis']['cobertura']==[F(1),F(1,2),F(2,3),F(3,4),F(4,5)]
 assert p['perfil']['procedimientos']['ED-08.05']['valor'][-1]==[3,4,F(4,5)]
 assert p['perfil']['cobertura']['conteos'][1]==4 and len(p['sets']['D'])==5
 original=hid(p);p['selected']['1']['value']=700
 assert hid(frozen.materialize(cfg0))==original and _cached.cache_info().hits>0
 a[0]['value']=999
 assert hid(frozen.materialize(cfg0))==original
 cases=[]
 def compare_case(name,x,y):
  assert canon(x)==canon(y),(name,x,y)
  cases.append(dict(caso=name,esperado=y,obtenido=x))
 for positions in (None,[0,1,None,3,4]):
  s=frozen.materialize(cfg0|dict(positions=positions))
  compare_case('HA19 '+str(positions),[s['axis']['estado'],s['perfil']['procedimientos']['ED-02.01']['valor'],s['perfil']['procedimientos']['ED-08.07']['estado']],[INC,F(3),INC])
 z=[obs(i,i,day(i)) for i in [1,3,6]]
 for kind,pos,unit in [('CALENDAR',[1,3,6],'DAY'),('MATCH',[1,2,3],'partido'),('APPEARANCE',[0,1,2],'aparición')]:
  sm=Universe.build(z,list('136'),cfg0).materialize(cfg0|dict(axis=kind,positions=pos,axis_unit=unit))
  compare_case('HA20 '+kind,sm['axis']['rachas'],[1,6] if kind=='CALENDAR' else [3,3])
  if kind=='CALENDAR':
   proc=sm['perfil']['procedimientos']
   compare_case('pendiente y ACF irregulares',[proc['ED-08.07']['valor'],proc['ED-08.08']['estado']],[F(1),NA])
 sm=Universe.build(z,list('123456'),cfg0).materialize(cfg0|dict(window='EXPECTED',n=6))
 compare_case('HA21 marco no recibido',[sm['axis']['cobertura'][-1],sm['axis']['medias'][-1],sm['perfil']['cobertura']['conteos'][:4]],[F(1,2),F(10,3),[6,3,3,3]])
 for changes in [dict(weight='context',factor_time='2027-01-01T00:00Z',factors=[{'1':1}]),dict(weight='APPEARANCE',h=2)]:
  compare_case('disponibilidad '+changes['weight'],evaluate(z,list('123456'),cfg0|changes)['estado'],INC)
 sm=Universe.build(rows([1,None,3]),list('123'),cfg0).materialize(cfg0|dict(weight='APPEARANCE',h=1))
 compare_case('edades sin comprimir',[sm['ages'],sm['weights']['mean']],[[2,0],F(13,5)])
 sm=Universe.build(z,list('136'),cfg0).materialize(cfg0|dict(weight='context',factor_time=day(1),factors=[dict(zip('136',[0,1,1]))],similarity=True))
 compare_case('peso cero',[sm['weights']['n'],sm['weights']['positivos'],sm['weights']['ess'],sm['weights']['mean']],[3,2,F(2),F(9,2)])
 c=cfg(window='LAST',n=2,expr=['starter',True])
 r=rows([1,2,3])
 for j,v in enumerate(r):v['meta']={'starter':[j==1,day(1)],'minutes':[[90,45,15][j],day(1)]}
 u=universe(r,list('123'),c)
 sm=sample(u,c)
 compare_case('EA02',expand(u,sm,2,'autorización sintética',expr=[])['sets']['S'],['2','3'])
 compare_case('exposición',sample(u,c|dict(weight='minutes',expr=[],n=3))['weights']['mean'],F(3,2))
 compare_case('estructura NA explícita',axis('MATCH',[0,1,2],['HIT',NA,'HIT'])['rachas'],[1,1])
 compare_case('recencia no racional',math.isclose(float(decay([1],2,'DAY')[0]),math.sqrt(.5),rel_tol=1e-12,abs_tol=1e-12),True)
 # Cuatro unidades y todos los contratos, comprobación básica de dominio y cobertura.
 contracts=[]
 for k,contract in prior.contracts.items():
  for code,unit in units.items():
   if unit not in contract['observacion']:continue
   v={'categoría':'X','instante':dict(periodo='H1',reloj='local',minuto=10),'proporción':0.5}.get(contract['naturaleza'],1)
   row=obs(1,v,day(1),unit=code,var=k)
   result=evaluate([row],['1'],cfg(unit=code,var=k))
   assert result['estado']==OK,(k,result)
   assert result['sample']['sets']['VS']==['1']
   contracts.append([k,code,result['estado']])
 save(X/'suplemento.json',dict(casos=cases,contratos=contracts,cache=_cached.cache_info()._asdict()))
 print(len(cases),len(contracts))
if __name__=='__main__':run()
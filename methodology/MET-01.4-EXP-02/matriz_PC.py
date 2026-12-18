from pruebas_PC import *
from collections import Counter
def readcsv(p):
 with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
catalog=load(A/'catalogo_variables.json')
assert all(v['dominio'] in ('entero >= 0','entero 0 o 1','real finito >= 0','real finito [0,1]','texto no vacío','periodo, reloj y tiempo no negativo') for v in catalog)
base=X.parent/'MET-01.4'
matrix=readcsv(base/'aplicabilidad.csv')
changes=[]
for cell in matrix:
 k=cell['variable'];v=prior.contracts[k];mp=cell['elemento']
 if mp=='MP-06.02' and 'jugador-encuentro' not in v['observacion']:
  assert cell['estado']=='CONDITIONAL'
  changes.append(dict(variable=k,elemento=mp,anterior=cell['estado'],actual=NA,razon='Contrato exclusivo de equipo. La recencia de apariciones individuales exige la misma unidad que MP-08.03. MATCH y calendario se mantienen.'))
  cell.update(estado=NA,razon=changes[-1]['razon'],implementacion='validate',control='contraste_DC')
table(X/'aplicabilidad.csv',matrix)
table(X/'cambios_matriz.csv',changes)
by={(c['variable'],c['elemento']):c['estado'] for c in matrix}
checks=[]
for item in readcsv(X/'funcional.csv'):
 k=item['variable'];unit=item['unidad'];kind=item['dominio']
 numeric=kind not in ('categoría','instante')
 code=next(id for id,label in units.items() if label==unit)
 rows=[obs(i,x,stamp(i),appearance=i-1,unit=code,var=k,meta={'minutes':[90,stamp(i)]}) for i,x in enumerate(f['domains'][kind][:2],1)]
 c=settings(expr=[],var=k,unit=code,axis='MATCH',axis_unit='partido',line=-1)
 u=build(rows,c)
 for mp,weight in [('MP-06.01','uniform'),('MP-06.02',REAL),('MP-06.02',ELIG),('MP-06.03','DAY'),('MP-06.04','minutes'),('MP-06.05','role'),('MP-06.06','context'),('MP-06.07','mix')]:
  cfg1=c|dict(weight=weight,h=1)
  if weight in ('context','role','mix'):
   parts=[{'1':1,'2':2}]
   if weight=='mix':parts.append({'1':2,'2':1});cfg1['alpha']=[0.5,0.5]
   cfg1.update(factors=parts,factor_time=f['known'])
  try:state=sample(u,cfg1)['weights']['estado']
  except ValueError as error:
   if str(error)!=BAD:raise
   state=BAD
  possible=numeric and (weight not in (REAL,ELIG) or 'jugador-encuentro' in prior.contracts[k]['observacion']) and (weight!='minutes' or kind=='conteo' and code=='PLAYER_MATCH')
  assert (state==OK)==possible and (not possible or by[k,mp]!=NA)
  checks.append(dict(variable=k,unidad=unit,elemento=mp,variante=weight,matriz=by[k,mp],observado=state,motivo='operación admisible' if possible else 'sin escala aritmética' if not numeric else 'sin exposición individual elegible para la operación'))
 assert by[k,'MP-09.04']!=NA and item['perfil']==OK
 assert (item['r90']==OK)==(kind=='conteo' and code=='PLAYER_MATCH')
 for kind_axis,unit_axis,mp in [(REAL,'aparición','MP-08.03'),(ELIG,'aparición elegible','MP-08.03'),('MATCH','partido','MP-08.04'),('CALENDAR','DAY','MP-08.05')]:
  sm=sample(u,c|dict(axis=kind_axis,axis_unit=unit_axis))
  ax=sm['axis']
  possible=numeric and by[k,mp]!=NA
  assert (ax['estado']==OK)==possible
  if possible:assert ax['rachas']==[2,2]
  checks.append(dict(variable=k,unidad=unit,elemento=mp,variante=kind_axis,matriz=by[k,mp],observado=ax['estado'],motivo='umbral cuantitativo' if possible else 'orden sin umbral cuantitativo o unidad individual no admitida'))
table(X/'contraste_DC.csv',checks)
print(len(checks),len(set((r['variable'],r['elemento']) for r in checks)),Counter(r['estado'] for r in matrix))

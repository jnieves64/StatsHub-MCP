from base4 import *
norm,proto=[p.read_text(encoding='utf8') for p in docs]
mp=re.findall(r'^- (MP-\d+\.\d+): (.+)$',norm,re.M)
ps=re.findall(r'^\| (PS-\d+) \| (.*?) +\|',norm,re.M)
assert len(mp)==67 and len(ps)==20
mapping=['1 5 3 4 6 2','E1 E1 E1 E1 E1 E1 E1 E1','11 14 15 13 12 12 13 14','7 8 9 10 10 29','16 16 16 16 16 17 17 34','21 22 23 24 25 25 25 26 27','29 29 29 29 31 31 32 32','36 36 37 37 37 34 1','38 38 39 40 E9 39 39']
func=['universe key universe universe utc universe','sample '*8,'sample predicate predicate logic logic logic predicate sample','sample sample sample sample sample compare','coverage '*8,'weights decay decay rates compose compose compose norm weights','compare compare compare compare expand expand expand expand','axis axis axis axis axis axis universe','hid config canon integrate universe universe canon']
def label(v):return ('EX-M%02d'%int(v[1:])) if v.startswith('E') else 'PT-M%02d'%int(v)
def build():
 trace=[];rows=[]
 for (code,title),test,fn in zip(mp,' '.join(mapping).split(),' '.join(func).split(),strict=True):
  group=int(code[3:5]);idx=int(code[-2:])
  test=label(test)
  trace.append(dict(id=code,titulo=title,funcion='motor4.'+fn,prueba=test))
  for v in load(A/'catalogo_variables.json'):
   typ=v['naturaleza'];state='APPLICABLE'
   why='Operación sobre claves, marco o estados independiente del valor'
   if group==2 or group==4 or group==7 and idx>=5:
    state='CONDITIONAL';why='Requiere horizonte y metadatos específicos conocidos al corte'
    if code=='MP-02.08':why='Solo modalidad ajustada acreditada y separada'
    if code=='MP-02.05' and 'jugador-encuentro' not in v['observacion']:state='NOT_APPLICABLE';why='Sin unidad individual para rol de jugador'
   if group==6:
    state='CONDITIONAL';why='Sobre VS con masa positiva y factores conocidos'
    if idx==4 and (typ!='conteo' or 'jugador-encuentro' not in v['observacion']):state='NOT_APPLICABLE';why='Tasa por minuto individual exige conteos de jugador'
    elif typ in ('categoría','instante'):state='NOT_APPLICABLE';why='Estimador ponderado aritmético sin escala numérica'
   if group==8 or code in ('MP-03.02','MP-03.03','MP-09.04'):
    state='CONDITIONAL';why='Eje y denominadores o metadatos compatibles, según perfil'
    if code=='MP-08.03' and 'jugador-encuentro' not in v['observacion']:state='NOT_APPLICABLE';why='Sin apariciones individuales'
   rows.append(dict(variable=v['id'],elemento=code,dominio=typ,unidad=v['unidad'],observacion='|'.join(v['observacion']),estado=state,razon=title+' — '+why,control=test,implementacion=fn))
 principles=[dict(id=k,titulo=t,prueba=label(n),funcion='motor4') for (k,t),n in zip(ps,'38 6 1 3 11 20 14 18 32 7 23 22 26 27 30 31 32 34 39 40'.split(),strict=True)]
 for name,data in [('inventario_MP',trace),('principios_PS',principles),('trazabilidad',trace+principles),('aplicabilidad',rows)]:table(X/(name+'.csv'),data)
if __name__=='__main__':build()
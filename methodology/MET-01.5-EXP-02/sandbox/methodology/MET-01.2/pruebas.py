import itertools, copy, types, os, time, sys, math
from registro import *
from fixtures import *
import motor as m

filas=[]
def normal(x):
    if isinstance(x,F): return str(x) if x.denominator!=1 else x.numerator
    if isinstance(x,float) and not math.isfinite(x): return repr(x)
    if isinstance(x,(tuple,list)): return list(map(normal,x))
    if isinstance(x,dict): return {k:normal(v) for k,v in x.items()}
    return x

def prueba(g,n,e,o,entrada=None,ids='OFF-01',reg='',modo='original',unidad='eventos'):
    e,o,entrada=map(normal,(e,o,entrada))
    ok=canon(e)==canon(o)
    if type(e) is float and type(o) is float:
        ok=math.isclose(e,o,abs_tol=1e-12,rel_tol=1e-12)
    estado=o if isinstance(o,str) and o in ('INVALID','INCOMPLETE','UNVERIFIED','INCOMPATIBLE','NOT_APPLICABLE','DIAGNOSTIC') else 'VALID'
    filas.append(dict(prueba=pt(g),subcaso=n,variables=ids,regla=reg,entrada=entrada,esperado=e,obtenido=o,
        resultado='PASS' if ok else 'FAIL',estado=estado,modalidad=modo,unidad=unidad,version='1.0',fuente='sintética MET-01.2-C',periodo='REG' if g not in ('11','12') else 'ver entrada'))

def ejecutar(dest):
    ts=time.time()
    inicio=time.perf_counter()
    for g,t,bien,mal in dom:
        for x in bien+mal:
            prueba(g,repr(x),not any(x is y for y in mal),m.dominio(t,x),x,'OFF-01' if g=='01' else 'DIS-04','RIM-'+g,unidad='eventos' if g=='01' else 'fracción')
    for g,n,d,k,e in [('03',3,60,1,F(1,20)),('03',3,60,90,F(9,2)),('03',3,-1,1,'INVALID'),
                      ('04',0,0,90,'NOT_APPLICABLE'),('04',3,0,90,'INVALID'),('09',3,65,90,F(54,13)),('09',0,65,90,0)]:
        prueba(g,f'{n}/{d} x{k}',e,m.razon(n,d,k,False),[n,d,k],'OFF-01 EXP-01','RIM-04','intensidad',f'eventos/{k} min')
    for n,e in [(0,'NOT_APPLICABLE'),(3,'INVALID')]:
        prueba('04',f'proporción {n}',e,m.razon(n,0),[n,0],'DIS-04','RIM-05','proporción','fracción')
    originales=[{'valor':4},{'valor':0},{'valor':None},{},{'valor':'NOT_APPLICABLE'},{'valor':-1}]
    archivo=dest+'/estados.json'
    guardar(archivo,[[r,m.estado(r)] for r in originales])
    for (r,s),ref,e in zip(json.loads(Path(archivo).read_text(encoding='utf8')),originales,['OBSERVED','ZERO','NULL','ABSENT','NOT_APPLICABLE','INVALID']):
        prueba('05',e,[ref,e,e],[r,s,m.estado(r)],ref)
    for x,ex,e in [(16,True,'VALID'),(15,True,'INVALID'),(15,False,'UNVERIFIED')]:
        v=[x,6,7,3]
        prueba('06',str((x,ex)),e,m.rim(9,v,True,exhaustiva=True,exclusiva=ex),[v,ex],'OFF-01 OFF-02 OFF-03 OFF-04','RIM-09')
    for ag,inc,d in [(0,False,11),(1,False,11),(1,True,10)]:
        v=[15,5,4,ag,inc]
        prueba('06',str(v),[F(1,3),F(5,d)],m.precision(*v),v,'OFF-01 OFF-02 OFF-04','RIM-05','SOT_INTERNA SOT_REF_OPTA','fracción')
    for x,e in [(48,[12,F(4,5)]),(61,'INVALID')]:
        prueba('07',str(x),e,m.pases(60,x,True),[60,x],'DIS-01 DIS-02 DIS-03 DIS-04','RIM-07','diferencia y precisión','eventos y fracción')
    for g,ps,t,k,ids,u in [('08',ratios,False,1,'DIS-01 DIS-02 DIS-04','fracción'),('10',tasas,True,90,'OFF-01 EXP-01','eventos/90 min')]:
        for i,modo in enumerate(['media','acumulada']):
            prueba(g,modo,esperados[g][i],m.combinar(ps,t,i==0,k),ps,ids,'RIM-04' if t else 'RIM-05',modo,u)
        for p in itertools.permutations(ps):
            prueba('X01',str(p),esperados[g][1],m.combinar(p,t,False,k),p,ids,'','acumulada',u)
        partes_nd=[m.combinar(b,t,False,k)[:2] for b in [ps[:1],ps[1:]]]
        prueba('X02',g,esperados[g][1],m.combinar(partes_nd,t,False,k),partes_nd,ids,'','recompuesta',u)
    for v,e in [(partes,13),(partes[:1],'INCOMPLETE'),([partes[0],('H2',47,98,7)],'INVALID')]:
        prueba('11',str(v),e,m.mitades(v),v,'OFF-01','RIM-10','suma')
    for v,e in [(tiempos,[48,95]),([('mixto',95)],'UNVERIFIED')]:
        prueba('12',str(v),e,m.eventos(v),v,'OFF-01','RIM-10','selección','minuto absoluto')
    prueba('13','dos perspectivas',{'A':[13,10],'B':[10,13],'total':23},m.colectivo(13,10),[13,10],'OFF-01','RIM-11','colectiva')
    datos=[jugadores,pases_ab,cadena]
    copia=copy.deepcopy(datos)
    h=hash_obj(datos)
    for g,modo,v,e in [('14','original',[ab],3),('14','directa',[ab],5),('15','directa',cadena,5),('15','cadena',cadena,6),
                       ('15','ciclo',cadena+[('C','A','H2',40)],'INVALID'),('15','duplicado',[ab,ab],'INVALID'),
                       ('15','tiempo',negativos[12][1],'INVALID'),('15','equipo',cadena,'INCOMPATIBLE'),('15','encuentro',cadena,'INCOMPATIBLE'),
                       ('16','directa',[ab],[30,40,F(3,4)]),('X03','sin cobertura',[ab],'INCOMPLETE'),('X03','sin jugador',cadena,'INCOMPLETE')]:
        j=pases_ab if g=='16' else jugadores
        if modo in ('equipo','encuentro'): j=j|{'B':('M','X',2,None) if modo=='equipo' else ('X','T',2,None)}
        if modo=='sin jugador': j={k:r for k,r in j.items() if k!='C'}
        args=[j,v,'A',modo if modo in ('directa','original') else 'cadena',modo!='sin cobertura']
        prueba(g,modo,e,m.relevo(*args),args,('DIS-04' if g=='16' else 'OFF-01')+' EXP-06 EXP-07 EXP-08 EXP-09','RIM-13',args[3],'fracción' if g=='16' else 'eventos')
    for i,(a,b) in enumerate(zip(positivos,negativos),1):
        r=f'RIM-{i:02}'
        for v,c,e in [(a,True,'VALID'),(b,True,'DIAGNOSTIC' if i>=14 else 'INVALID')]+([(b,False,'UNVERIFIED')] if 6<=i<=13 else []):
            prueba('18',r+' '+e,e,m.rim(i,v,c,exhaustiva=True,exclusiva=True,disjunta=True,cobertura=True),[v,c],vinculos[r],r,'control','dominio de la regla')
    prueba('17','contenido',copia,datos,None,'OFF-01 DIS-04 EXP-08 EXP-09')
    prueba('17','SHA-256',h,hash_obj(datos),None,'OFF-01 DIS-04 EXP-08 EXP-09',unidad='SHA-256')
    validar_catalogo()
    fila=['EXP-01','1.0','jugador-encuentro','minutos','original','REG',60]
    for g,pos,x in [('X04',3,'segundos'),('X04',2,'equipo-encuentro'),('X05',4,'ajustada')]:
        otra=fila.copy()
        otra[pos]=x
        prueba(g,x,'INCOMPATIBLE',m.sumar([fila,otra]),[fila,otra],'EXP-01','','suma','minutos')
    prueba('X04','compatible',120,m.sumar([fila,fila]),[fila,fila],'EXP-01','','suma','minutos')
    mutaciones()
    guardar(dest+'/contenido.json',dict(catalogo=cat,metricas=metricas,casos=filas))
    guardar(dest+'/meta.json',dict(pid=os.getpid(),inicio_unix=ts,duracion_s=time.perf_counter()-inicio,python=sys.version,ejecutable=sys.executable,entorno=sys.prefix))

cat=list(catalogo())
vinculos={r:' '.join(c['id'] for c in cat if r in c['integridad']) for r in [f'RIM-{i:02}' for i in range(1,16)]}


def validar_catalogo():
    indice={}
    claves=set('id tecnico nombre version familia naturaleza dominio unidad observacion periodos exposicion componentes agregacion origen derivadas relaciones integridad soporte_candidato fuente homologacion version_mapa comercial'.split())
    ids={f'{p}-{i:02}' for p,n in zip('OFF DIS DEF DCP GK TER EXP'.split(),[12,10,10,8,6,8,10]) for i in range(1,n+1)}
    prueba('19','identificadores',sorted(ids),sorted(c['id'] for c in cat),ids='todos')
    for r in cat:
        k=r['id']
        t=r['naturaleza']
        ok=(set(r)==claves and all(r[c] for c in claves-{'derivadas','relaciones'})
            and r['version']=='1.0' and r['homologacion']==r['comercial']=='UNVERIFIED'
            and r['periodos']==['H1+añadido','H2+añadido','REG']
            and set(r['observacion'])<=set('jugador-encuentro equipo-encuentro árbitro-encuentro encuentro'.split())
            and set(r['relaciones'])<=ids and t in dominios and (r['dominio'],r['unidad'])==dominios[t][:2]
            and (r['origen']=='estimación')==(k in ('OFF-11','OFF-12')) and registrar(indice,r)=='VALID')
        prueba('19',k,True,ok,k,k,modo='estructura',unidad='contrato')
    r=cat[0]
    prueba('19','duplicado','INVALID',registrar(indice,r))
    nueva=r|dict(version='2.0',nombre='Remates sintéticos revisados')
    prueba('19','versiones',['VALID',r,nueva],[registrar(indice,nueva),indice.get(('OFF-01','1.0')),indice.get(('OFF-01','2.0'))])
    prueba('19','texto','UNVERIFIED',homologar(r,r['nombre']))
    mapa=dict(proveedor='sintético',version='2.0',campo=r['nombre'],id=r['id'],definicion='1.0',evidencia='fixture')
    prueba('19','mapa obsoleto','INCOMPATIBLE',homologar(r,r['nombre'],mapa),mapa)
    for t,k,x,e in [('modelo','OFF-11',0.4,True),('modelo','OFF-12',float('inf'),False),('modelo','OFF-11',-1,False),
                    ('categoría','EXP-04','lateral',True),('binaria','EXP-02',2,False),('instante','EXP-06',{'periodo':'H1','minuto':4},False),
                    ('instante','EXP-07',{'periodo':'H2','minuto':95,'reloj':'absoluto'},True)]:
        prueba('19',k+repr(x),e,m.dominio(t,x),x,k,modo='dominio',unidad=t)

def mutaciones():
    fuente=Path('motor.py').read_text(encoding='utf-8-sig')
    for nombre,antes,despues,control,ref,k in [
        ('ausente',"return 'ABSENT'","return 'ZERO'",lambda z:z.estado({}),'ABSENT','OFF-01'),
        ('media','if media else razon','if True else razon',lambda z:z.combinar(ratios)[2],F(79,110),'DIS-04'),
        ('prórroga','if p in REG]','if p in (*REG,"ET")]',lambda z:z.eventos(tiempos),[48,95],'OFF-01'),
        ('original','base=datos[inicio][:2]','datos["Z"]=datos[inicio]; base=datos[inicio][:2]',inmutable,True,'OFF-01'),
        ('negativo','type(x) is int and x >= 0','type(x) is int',lambda z:z.dominio('conteo',-1),False,'OFF-01')]:
        assert fuente.count(antes)==1
        z=types.ModuleType('aislado')
        exec(compile(fuente.replace(antes,despues),nombre,'exec'),z.__dict__)
        base,mut=control(m),control(z)
        prueba('X06',nombre,[ref,True],[base,normal(mut)!=normal(ref)],{'mutante':normal(mut)},k,modo='mutación',unidad='control')

def inmutable(z):
    j=copy.deepcopy(jugadores)
    z.relevo(j,cadena,'A','cadena',True)
    return j==jugadores

if __name__=='__main__':
    ejecutar(sys.argv[1])


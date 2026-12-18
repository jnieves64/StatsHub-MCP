from fractions import Fraction as F
from math import isfinite
from registro import tipos

V,I,N,C,U,A='VALID','INVALID','INCOMPLETE','INCOMPATIBLE','UNVERIFIED','NOT_APPLICABLE'
REG=('H1','H2')
def natural(x):
    return type(x) is int and x >= 0

def real(x):
    return type(x) in (int,F) or type(x) is float and isfinite(x)

def dominio(t,x):
    if t=='conteo': return natural(x)
    if t=='proporción': return real(x) and 0<=x<=1
    if t in ('modelo','duración'): return real(x) and x>=0
    if t=='binaria': return natural(x) and x<=1
    if t=='categoría': return isinstance(x,str) and bool(x.strip())
    if t=='instante':
        return isinstance(x,dict) and x.get('periodo') in REG and x.get('reloj') in ('absoluto','local') and dominio('duración',x.get('minuto'))
    return False

def estado(r):
    if 'valor' not in r: return 'ABSENT'
    x=r['valor']
    if x is None: return 'NULL'
    if x==A: return A
    if not natural(x): return I
    return 'OBSERVED' if x else 'ZERO'

def absoluta(r):
    s=estado(r)
    if s in ('ABSENT','NULL'): return N
    return r['valor'] if s in ('ZERO','OBSERVED') else s

def razon(n,d,escala=1,proporcion=True):
    if n is None or d is None: return N
    if not natural(n) or not dominio('duración',d) or not real(escala) or escala<=0: return I
    if d==0: return A if n==0 else I
    if proporcion and n>d: return I
    return F(n)*F(escala)/F(d)

def combinar(pares,tasa=False,media=False,escala=1):
    if not pares: return N
    valores=[]
    for n,d in pares:
        x=razon(n,d,escala,not tasa)
        if isinstance(x,str): return x
        valores.append(x)
    n=sum(p[0] for p in pares)
    d=sum(F(p[1]) for p in pares)
    valor=sum(valores)/len(valores) if media else razon(n,d,escala,not tasa)
    return n,d,valor

def precision(total,sot,bloq,autogoles,incluidos):
    if type(incluidos) is not bool: return U
    if not all(map(natural,[total,sot,bloq])) or (incluidos and not natural(autogoles)): return I
    elegibles=total-bloq-(autogoles if incluidos else 0)
    return razon(sot,total),razon(sot,elegibles)

def pases(intentos,completos,compatible):
    if compatible is not True: return U
    p=razon(completos,intentos)
    if not natural(intentos) or p in (I,N): return p
    return intentos-completos,p

def sumar(filas):
    if not filas: return N
    # id, versión, observación, unidad, modalidad, periodo, valor
    if any(f[:-1]!=filas[0][:-1] for f in filas): return C
    k,_,_,unidad,modo,periodo,_=filas[0]
    if periodo not in (*REG,'REG'): return U
    if modo!='original' or tipos.get(k,'conteo') not in ('conteo','duración'): return C
    if unidad!=('minutos' if k=='EXP-01' else 'eventos'): return C
    valores=[f[-1] for f in filas]
    if None in valores: return N
    if not all(dominio(tipos.get(k,'conteo'),x) for x in valores): return I
    return sum(map(F,valores)) if k=='EXP-01' else sum(valores)

def mitades(filas):
    # extremos en reloj transcurrido común, intervalos semiabiertos
    if any(f[0] not in REG for f in filas): return U
    if len(set(f[0] for f in filas))!=len(filas): return I
    if len(filas)!=2: return N
    (_,a,b,x),(_,c,d,y)=sorted(filas)
    if not all(map(natural,[a,b,c,d,x,y])) or b<=a or d<=c or b>c: return I
    if a!=0 or b<c: return N
    return x+y

def eventos(filas):
    if any(p not in (*REG,'ET','PEN') for p,m in filas): return U
    if any(not natural(m) for p,m in filas): return I
    return [m for p,m in filas if p in REG]

def colectivo(a,b):
    if not all(map(natural,[a,b])): return I
    return {'A':[a,b],'B':[b,a],'total':a+b}

def relevo(datos,enlaces,inicio,modo,completa):
    # datos por jugador -> encuentro, equipo, eventos, intentos opcionales
    if modo not in ('original','directa','cadena'): return C
    if inicio not in datos: return N
    base=datos[inicio][:2]
    if not all(base): return N
    salidas={}
    entradas=set()
    for x,y,p,m in enlaces:
        if x not in datos or y not in datos: return N
        if datos[x][:2]!=base or datos[y][:2]!=base: return C
        if p not in REG or not natural(m) or x==y or x in salidas or y in entradas: return I
        salidas[x]=(y,(REG.index(p),m))
        entradas.add(y)
    for x,(y,t) in salidas.items():
        if y in salidas and salidas[y][1]<=t: return I
    if modo!='original' and completa is not True: return N
    cadena=[inicio]
    while cadena[-1] in salidas:
        cadena.append(salidas[cadena[-1]][0])
    elegidos=cadena[:{'original':1,'directa':2,'cadena':len(cadena)}[modo]]
    pares=[datos[j][2:] for j in elegidos]
    if any(n is None for n,d in pares): return N
    if any(not natural(n) for n,d in pares): return I
    if all(d is None for n,d in pares): return sum(n for n,d in pares)
    return combinar(pares)

def rim(j,v,compatible=None,**cond):
    if 6<=j<=13:
        necesarias={9:['exhaustiva','exclusiva'],10:['exhaustiva','disjunta'],12:['cobertura'],13:['cobertura']}
        if compatible is not True or any(cond.get(c) is not True for c in necesarias.get(j,[])): return U
    if j<=3: ok=dominio(['conteo','proporción','duración'][j-1],v[0])
    elif j in (4,5):
        r=razon(*v,proporcion=j==5)
        return r if isinstance(r,str) else V
    elif j==13:
        r=relevo(*v)
        return r if isinstance(r,str) else V
    elif not all(map(natural,v)): return I
    elif j in (6,7,8): ok=v[0]<=v[1]
    elif j==11: ok=v[:2]==v[2:][::-1]
    else: ok=v[0]==sum(v[1:])
    return V if ok else ('DIAGNOSTIC' if j>=14 else I)


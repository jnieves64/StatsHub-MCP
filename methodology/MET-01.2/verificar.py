"""Verificación sin importar los módulos de cálculo o de generación."""
import csv,json,hashlib,sys
from fractions import Fraction as Q
from pathlib import Path
assert __debug__
def leer(p):
    return json.loads(Path(p).read_text(encoding='utf8'))
def csvdatos(p):
    with open(p+'.csv',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
def canon(v):
    return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
for p,h in leer('manifest.json').items():
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
r=leer('resultados.json')
a,b=[leer(i+'/contenido.json') for i in 'AB']
assert canon(a)==canon(b) and leer('A/meta.json')['pid']!=leer('B/meta.json')['pid']
assert [hashlib.sha256(canon(a).encode()).hexdigest()]*2==r['sha256']
assert a['catalogo']==leer('catalogo_variables.json') and a['metricas']==leer('metricas_derivadas.json')
assert len(csvdatos('catalogo_variables'))==len(a['catalogo'])==64
assert len(csvdatos('principios_matematicos'))==20 and len(csvdatos('reglas_integridad'))==15
assert all(x['principios'] and x['variables'] for x in csvdatos('matriz_trazabilidad'))
casos=r['subcasos']
assert casos[:-3]==a['casos']
assert len(casos)==len(csvdatos('matriz_pruebas'))==len(csvdatos('matriz_trazabilidad'))
assert len({(v['prueba'],v['subcaso']) for v in casos})==len(casos)
for pref,cuentas in [('PT',[11,11,3,4,6,6,2,2,2,2,3,2,1,2,7,1,2,38,76,3]),('EX',[8,2,2,3,1,5])]:
    for i,n in enumerate(cuentas,1):
        g=f'{pref}-M{i:02}'
        assert sum(x['prueba']==g for x in casos)==n,g
for x in casos:
    assert canon(x['esperado'])==canon(x['obtenido']) and x['resultado']=='PASS',x
    v=x['obtenido']
    if x['modalidad']=='intensidad' and x['estado']=='VALID':
        n,d,k=x['entrada']
        assert Q(v)==Q(n*k,d)
    if x['modalidad'] in ('media','acumulada','recompuesta'):
        p=x['entrada']
        k=90 if '90' in x['unidad'] else 1
        n,d=map(sum,zip(*p))
        ref=sum(Q(i*k,j) for i,j in p)/len(p) if x['modalidad']=='media' else Q(k*n,d)
        assert v[:2]==[n,d] and Q(v[2])==ref
    if x['modalidad']=='SOT_INTERNA SOT_REF_OPTA':
        n,s,bloq,ag,inc=x['entrada']
        assert list(map(Q,v))==[Q(s,n),Q(s,n-bloq-ag*inc)]
    if x['prueba']=='PT-M16':
        assert v[:2]==[30,40] and Q(v[2])==Q(18+12,20+20)
assert len(r['criterios'])==14 and all(c['estado']=='PASS' for c in r['criterios'].values())
def mapa(p):
    return {x['ruta']:x['sha256'] for x in csvdatos(p)}
pre=mapa('antes')
assert pre==mapa('despues') and len(pre)==6973
for p,h in pre.items():
    with (Path('../..')/p).open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest().upper()==h,p
print('PASS',len(casos),'subcasos',len(pre),'protegidos',r['sha256'][0])



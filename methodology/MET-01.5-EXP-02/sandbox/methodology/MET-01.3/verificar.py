"""No importa motor, arnés ni generador de informes."""
from pathlib import Path
import json,csv,hashlib,math,zipfile,os
from fractions import Fraction as F
def read(p): return json.loads(Path(p).read_bytes())
def digest(b): return hashlib.sha256(b).hexdigest()
def rows(p):
    with open(p,encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def eq(x,y):
    if isinstance(x,list): return isinstance(y,list) and len(x)==len(y) and all(eq(a,b) for a,b in zip(x,y))
    if type(x) is float: return math.isfinite(y) and math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
    if type(x) in (int,str) and type(y) in (int,str):
        try: return F(x)==F(y)
        except ValueError: pass
    return type(x)==type(y) and x==y
def check():
    assert __debug__
    manifest=read('manifest.json')
    for p,h in manifest.items(): assert digest(Path(p).read_bytes())==h,p
    before=read('antes.json')
    assert before==read('despues.json')
    root=Path.cwd().parent.parent
    for p,h in before.items():
        with (root/p).open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==h,p
    r=read('resultados.json')
    raw=Path('A.json').read_bytes()
    assert raw==Path('B.json').read_bytes() and r['hashes']==[digest(raw)]*2
    assert read('A_meta.json')['pid']!=read('B_meta.json')['pid']
    original=read('inventario.json')
    for p,h in original['sha256'].items(): assert digest(Path(p).read_bytes())==h
    current=read('inventario_autorizado.json')
    assert current['inicial']==digest(Path('inventario.json').read_bytes())
    assert current['adenda']==digest(Path('adenda.py').read_bytes())
    assert len(original['casos'])==252 and len(current['casos'])==len(r['casos'])==260
    assert len(set((a,b) for a,b,c in current['casos']))==260
    assert read('A.json')['casos']==r['casos'][:236]
    for row,(g,k,x) in zip(r['casos'],current['casos']):
        assert (g,k,x)==(row['grupo'],row['caso'],row['esperado'])
        assert row['estado']=='PASS' and eq(x,row['obtenido']),row
    assert len(r['grupos'])==38 and all(v['aprobados']==v['esperados']==v['ejecutados'] for v in r['grupos'].values())
    a=read('fixtures.json')[0]
    m=[sum(F(v-2)**i for v in a)/6 for i in (2,3,4)]
    assert m==[F(8,3),3,F(50,3)]
    actual=[v['obtenido'] for v in r['casos'] if v['caso']=='FD01 autorizado']
    assert eq([math.sqrt(float(m[1]**2/m[0]**3)),str(m[2]/m[0]**2-3)],actual)
    assert len(read('referencias.json'))==57
    assert len(rows('principios_descriptivos.csv'))==12
    assert len(rows('matriz_aplicabilidad.csv'))==64
    assert len(rows('matriz_pruebas.csv'))==len(rows('matriz_trazabilidad.csv'))==260
    assert len(r['criterios'])==16 and all(v['estado']=='PASS' for v in r['criterios'].values())
    mutants=read('mutaciones.json')
    assert len(mutants)==10 and all(v['detectada'] and eq(v['esperado'],v['control']) and not eq(v['esperado'],v['incorrecto']) for v in mutants)
    old=read('regresion.json')
    assert old['hashes']==['548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d']*2
    assert len(old['subcasos'])==205 and all(v['resultado']=='PASS' for v in old['subcasos'])
    rc=rows('resultados_rendimiento.csv')
    assert len(rc)==12
    for j,v in enumerate(rc):
        n,m=[(100,20),(500,50),(2000,50),(5000,100)][j//3]
        assert n==int(v['completados'])==int(v['perfiles']) and m==int(v['observaciones'])
        assert all(math.isfinite(float(x)) and float(x)>0 for k,x in v.items() if k!='escenario')
        assert math.isclose(float(v['perfiles_s'])*float(v['total_s']),n,rel_tol=1e-12)
    out=Path('MET-01.3_evidencias_auditoria.zip')
    if out.exists():
        with zipfile.ZipFile(out) as z:
            assert z.testzip() is None and sorted(z.namelist())==sorted([*manifest,'manifest.json'])
            for name in z.namelist(): assert z.read(name)==Path(name).read_bytes()
        assert digest(out.read_bytes())==Path('zip_sha256.txt').read_text().strip()
    print('PASS',len(before),len(manifest),digest(raw))
if __name__=='__main__': check()


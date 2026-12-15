"""Comprobación independiente. No importa el constructor ni los procedimientos."""
from util import *
import math,zipfile,statistics
def digest(path):return sha(Path(path).read_bytes())
def same(a,b):
    if type(a)==float:return math.isfinite(b) and math.isclose(a,b,abs_tol=1e-12,rel_tol=1e-12)
    if type(a)==list:return isinstance(b,list) and len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    if type(a) in (int,str) and type(b) in (int,str):
        try:return F(a)==F(b)
        except ValueError:pass
    return type(a)==type(b) and a==b
def measurements(path):
    records=readcsv(path)
    assert len(records)==24 and len({r['id'] for r in records})==24
    assert sum(int(r['completados']) for r in records)==45600
    assert sum(int(r['observaciones']) for r in records)==3762000
    scenarios=[(100,20),(500,50),(2000,50),(5000,100)]
    for i,r in enumerate(records):
        n,m=scenarios[i//6]
        mode=['CORE','FULL'][i%6//3]
        assert r['id']==f'RC-F{i//6+1:02}.{mode}.{i%3+1}'
        assert int(r['completados'])==n and int(r['n'])==m and int(r['observaciones'])==n*m
        assert len(bytes.fromhex(r['sha256']))==32 and int(r['bytes'])>0 and int(r['pico_python_bytes'])>0
        assert r['tracemalloc']==('completa' if i%3==0 else 'solo primer perfil')
        listed=set(json.loads(r['lista']))
        assert len(listed)==int(r['ejecutados'])==(82 if mode=='FULL' else 27)
        assert len(json.loads(r['no_solicitados']))==int(r['omitidos'])==82-len(listed)
        assert not listed.intersection(json.loads(r['no_solicitados']))
        for key in ('preparacion','validacion','aplicabilidad','calculo','diagnostico','serializacion','total','perfiles_s'):
            assert math.isfinite(float(r[key])) and float(r[key])>0
        assert math.isclose(n/float(r['total']),float(r['perfiles_s']),rel_tol=1e-12)
def check():
    assert __debug__
    manifest=load('manifest.json')
    for name,h in manifest.items():assert digest(name)==h,name
    pre=load('antes.json')
    assert pre==load('despues.json') and inventory()['archivos']==pre['archivos']
    guard=load('carpeta_restringida.json')
    assert guard['antes']==guard['despues']==[]
    frozen=load('plan_congelado.json')
    for name,h in frozen['archivos'].items():assert digest(name)==h
    result=load('resultados.json')
    assert len(result['casos'])==len(frozen['casos'])==187
    for row,(g,k,v) in zip(result['casos'],frozen['casos']):
        assert [row['grupo'],row['caso'],row['esperado']]==[g,k,v]
        assert same(v,row['obtenido']) and row['estado']=='PASS',row
    assert len(result['grupos'])==38 and len(result['criterios'])==20
    for section in ('grupos','criterios'):assert all(v['estado']=='PASS' for v in result[section].values())
    assert len(readcsv('matriz_pruebas.csv'))==len(readcsv('matriz_trazabilidad.csv'))==187
    assert len(load('auditoria_algebraica.json'))==21 and all(v['estado']=='PASS' for v in load('auditoria_algebraica.json'))
    assert digest('A.json')==digest('B.json') and result['hashes']==[digest('A.json')]*2
    assert load('A_meta.json')['pid']!=load('B_meta.json')['pid']
    data=load('A.json')
    assert all(r in result['casos'] for r in data['casos'])
    full,core,custom,exp=data['perfiles']
    assert len(full['procedimientos'])==72 and len(full['diagnosticos'])==10
    info=full['procedimientos']|full['diagnosticos']
    assert all(v['estado']=='VALID' and v['sample_id']==full['sample_id'] for v in info.values())
    for profile in (core,custom):
        combined=profile['procedimientos']|profile['diagnosticos']
        assert all(combined[k]==info[k] for k in profile['seleccion'])
    ids={x['id'] for x in load('inventario_conceptual.json')}
    variables={x['id'] for x in load('variables.json')}
    assert len(ids)==82 and len(variables)==64 and set(info)==ids
    for suffix,n,prefix in [('descriptiva',4608,'ED'),('diagnostica',640,'DG')]:
        mat=readcsv('matriz_aplicabilidad_'+suffix+'.csv')
        assert len(mat)==n and {(v['variable'],v['elemento']) for v in mat}=={(k,key) for k in variables for key in ids if key.startswith(prefix)}
        assert all(r['regla'] and r['condiciones'] and r['justificacion'] and r['estado'] in ('APPLICABLE','CONDITIONAL','NOT_APPLICABLE','UNVERIFIED') for r in mat)
    for r in readcsv('matriz_correspondencia.csv'):
        assert 'def '+r['funcion']+'(' in Path(r['modulo']+'.py').read_text(encoding='utf-8-sig'),r
    x=list(map(F,load('fixtures.json')['a']))
    for key,v in [('02.01',statistics.mean(x)),('02.02',statistics.median(x)),('03.04',statistics.pvariance(x)),('03.05',statistics.variance(x)),('08.07',F(32,35)),('08.08',F(3,8))]:
        assert F(info['ED-'+key]['valor'])==v
    assert F(exp['procedimientos']['ED-07.07']['valor'])==F(27,5)
    mutations=load('mutaciones.json')
    for k,mut in mutations.items():
        assert len(mut)==10
        for row in mut:
            assert row['detectada'] and same(row['esperado'],row['control']) and not same(row['esperado'],row['incorrecto']),row
    reg=load('resultados_regresion.json')
    assert reg['hashes']==['9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87']*2
    assert reg['met012']['hashes']==['548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d']*2
    assert len(reg['casos'])==260 and reg['casos']==load(old/'resultados.json')['casos']
    assert len(reg['met012']['subcasos'])==205 and reg['met012']['subcasos']==load(prior/'resultados.json')['subcasos']
    assert len(reg['rendimiento'])==12
    measurements('resultados_rendimiento.csv')
    out=Path('MET-01.3-EXP-02_evidencias_auditoria.zip')
    if out.exists():
        with zipfile.ZipFile(out) as z:
            assert z.testzip() is None and sorted(z.namelist())==sorted([*manifest,'manifest.json'])
            for name in z.namelist():assert z.read(name)==Path(name).read_bytes()
        assert digest(out)==Path('zip_sha256.txt').read_text().strip()
    print('PASS',len(pre['archivos']),len(manifest),digest('A.json'))
if __name__=='__main__':check()


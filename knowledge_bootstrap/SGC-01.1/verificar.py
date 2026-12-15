"""Verificación independiente de las tablas y paquetes. No importa código histórico."""
import sys,hashlib,zipfile,json,csv
from pathlib import Path,PurePosixPath
from collections import Counter
out=Path(__file__).resolve().parent
root=out.parents[1]
src=out/'SGC-01.1_fuentes_documentales.zip'
audit=out/'SGC-01.1_evidencias_auditoria.zip'
def hashbytes(b):return hashlib.sha256(b).hexdigest()
def t(p):
    with (out/p).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def verify():
    if not __debug__:raise RuntimeError('Requiere comprobaciones activas')
    manifest=json.loads((out/'manifest.json').read_bytes())
    for name,h in manifest['archivos'].items():
        assert Path(name).name==name and hashbytes((out/name).read_bytes())==h,name
    assert hashbytes(src.read_bytes())==manifest['fuentes']['sha256']
    before=t('integridad_antes.csv')
    assert before==t('integridad_despues.csv')
    paths={x['ruta']:x['sha256'] for x in before if x['estado']=='HASH'}
    for rel,h in paths.items():
        assert not PurePosixPath(rel).is_absolute() and '..' not in PurePosixPath(rel).parts
        path=root/rel
        for p in [path,*path.parents]:
            if p==root:break
            assert not p.is_symlink() and not p.is_junction()
        with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h,rel
    doc=t('inventario_documental.csv')
    files={r['ruta']:r['sha256'] for r in doc if r['fuentes_zip']=='INCLUIDO'}
    assert len({r['id'] for r in doc})==len(doc)
    assert len(files)==manifest['fuentes']['archivos']
    with zipfile.ZipFile(src) as z:
        assert z.testzip() is None and sorted(z.namelist())==sorted(files)
        for name,h in files.items():
            assert paths[name]==h==hashbytes(z.read(name)),name
            assert not set(PurePosixPath(name).parts)&{'.venv','.git','__pycache__','node_modules','..'}
    members=t('inventario_paquetes_zip.csv')
    for p in {x['zip'] for x in members}:
        group=[r for r in members if r['zip']==p]
        assert paths[p]==group[0]['sha256_zip']
        assert len(group)==int(group[0]['entradas'])
        for r in group:
            assert r['coincidencia_local']=='IGUAL' and r['sha256']==paths[(Path(p).parent/r['entrada']).as_posix()]
    total=Counter(paths.values())
    total.update(r['sha256'] for r in members)
    assert Counter(r['sha256'] for r in t('duplicados_exactos.csv'))==Counter({h:n for h,n in total.items() if n>1})
    assert len(t('inventario_investigaciones.csv'))==52
    assert len(set(v['id'] for v in t('hallazgos_localizados.csv')))==11
    assert len(t('decisiones_localizadas.csv'))==15
    with zipfile.ZipFile(audit) as z:
        assert z.testzip() is None and sorted(z.namelist())==sorted([*manifest['archivos'],'manifest.json'])
        for name in z.namelist():assert z.read(name)==(out/name).read_bytes()
    for p in (src,audit):
        with zipfile.ZipFile(p) as z: print(p,len(z.namelist()),p.stat().st_size,hashbytes(p.read_bytes()))
    print('PASS',len(paths),'huellas verificadas')
if __name__=='__main__':verify()


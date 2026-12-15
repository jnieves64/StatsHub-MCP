from pathlib import Path
import os,stat,sys,csv,hashlib,re,json
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
assert ROOT.name=='StatsHub-MCP' and OUT.relative_to(ROOT).as_posix()=='knowledge_bootstrap/SGC-01.1'
assert all((ROOT/p).is_dir() for p in ['research','methodology','src','tests'])
def digest(b):return hashlib.sha256(b).hexdigest()
def filehash(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(name,x):
    (OUT/name).write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True),encoding='utf8')
def rows(name):
    with (OUT/name).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def table(name,data,keys=None):
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys or list(data[0]))
        w.writeheader()
        w.writerows(data)
def sensitive(rel):
    s=rel.casefold()
    if re.search(r'(^|/)(\.env[^/]*|\.aws|\.ssh|\.gnupg|\.npmrc|\.netrc|\.pypirc|\.git-credentials|\.codex|\.config)(/|$)|credential|credencial|secret|token|password|private.key|cookies?|session|\.pem$|\.pfx$|\.key$|\.p12$|\.keystore$|\.db$|\.sqlite',s):return 'Ruta de configuración, secreto o almacén sensible'
    if re.search(r'(^|/)(src/(auth|callback_server|client|storage)|tests/test_(auth_interfaces|connection|oauth_metadata)|main)\.py$',s):return 'Código de acceso o autenticación fuera del análisis de contenido'
    if s.endswith(('.jsonl','.request.json','.sent.json','.received.json')) or re.search(r'(^|/)server[^/]*\.json$',s):return 'Registro o sobre de transporte potencialmente sensible'
    if s.startswith('.git/'):return 'Metadatos internos Git y objetos históricos sin inspección de contenido'
    return ''
def classify(rel):
    s=rel.lower()
    if any(k in s.split('/') for k in ('.venv','venv','node_modules','site-packages','__pycache__','.pytest_cache','.mypy_cache','dist','build','.cache')):return 'Entorno, dependencia o caché'
    if s.endswith(('.pyc','.pyo','.witness','.flag','.gitignore')):return 'Artefacto auxiliar sin contenido metodológico'
    if '/evidencias/' in s and (s.endswith(('.ready.json','.raw.json','.model.json','injected.txt')) or re.search(r'/(worker|metrics-|virtual-|process-|snapshot-|wall\.|first\.process|resume\.process)',s)):return 'Intermedio generado de ejecución, se conserva la huella'
    return ''
def scan():
    out=[]
    def record(rel,state,size='',h='',why=''):
        out.append(dict(ruta=rel,estado=state,bytes=size,sha256=h,motivo=why))
    def walk(d):
        try:entries=sorted(os.scandir(d),key=lambda e:e.name)
        except OSError as e:
            record(d.relative_to(ROOT).as_posix(),'INACCESIBLE',why=type(e).__name__)
            return
        for e in entries:
            p=Path(e.path)
            if p==OUT:continue
            rel=p.relative_to(ROOT).as_posix()
            try:
                st=e.stat(follow_symlinks=False)
                if stat.S_ISLNK(st.st_mode) or getattr(st,'st_file_attributes',0)&1024:
                    record(rel,'ENLACE_EXCLUIDO',why='Sin seguir el destino')
                elif stat.S_ISDIR(st.st_mode):
                    if sensitive(rel) and not rel.startswith('.git/'):record(rel,'DIRECTORIO_EXCLUIDO',why=sensitive(rel))
                    else:walk(p)
                elif stat.S_ISREG(st.st_mode):
                    why=sensitive(rel)
                    if why:record(rel,'SIN_ACCESO_CONTENIDO',st.st_size,why=why)
                    else:record(rel,'HASH',st.st_size,filehash(p),classify(rel))
                else:record(rel,'ESPECIAL',why='No regular')
            except OSError as err:record(rel,'INACCESIBLE',why=type(err).__name__)
    walk(ROOT)
    return out
if __name__=='__main__':
    from collections import Counter
    path='integridad_'+sys.argv[1]+'.csv'
    assert not (OUT/path).exists()
    data=scan()
    table(path,data)
    print(Counter(r['estado'] for r in data),Counter(r['motivo'] for r in data))
    print([v['ruta'] for v in data if v['estado']=='INACCESIBLE'])


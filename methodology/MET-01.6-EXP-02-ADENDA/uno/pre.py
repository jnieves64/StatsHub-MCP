from pathlib import Path
import hashlib,os,sys,stat,unicodedata,json,zipfile,re,csv,io,platform,collections
M=Path('methodology');W=M/'MET-01.6';d=Path.home()/'Downloads';P=d/'MET-01.6-EXP-01_protocolo_experimental.md';N=d/'MET-01.6_especificacion_normativa.md'
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False,default=str)
def save(k,x):(W/k).write_text(dump(x),encoding='utf8')
def get(k):return json.loads((W/k).read_bytes())
def table(k,rows):
 with (W/k).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def scan(z,exception=False):
 names=set();total=0;out={}
 for i in z.infolist():
  n=i.filename.replace('\\','/');k=unicodedata.normalize('NFKC',n).casefold()
  assert k not in names and ':' not in k and len(k.split('/'))<=16
  assert all(t and t==t.rstrip('. ') for t in k.split('/')) and not stat.S_ISLNK(i.external_attr>>16)
  total+=i.file_size
  assert total<150000000 and i.file_size<50000000 and i.file_size<=max(1,i.compress_size)*500
  names.add(k);out[n]=z.read(i)
 assert z.testzip() is None
 man={k.replace('\\','/'):v for k,v in json.loads(out['manifest.json']).items()}
 missing=sorted(man.keys()-out.keys())
 assert set(out)==(set(man)-set(missing))|{'manifest.json'}
 if exception:assert len(out)==25 and len(man)==31 and missing==sorted('catalogo_variables.csv catalogo_variables.json fuentes.md fundamento_teorico.md informe.py metricas_derivadas.json nombres.txt'.split())
 else:assert not missing
 for k,b in out.items():
  if k=='manifest.json':continue
  v=man[k];assert v==sha(b) or v==dict(bytes=len(b),sha256=sha(b)),k
 return out,man,missing
def inputs():
 paths={};files=[];support={}
 for p,n,h in [(N,28224,'919abea6e6f30976d4609791c2027db3019a1244a59bc830b91e4c3fd0fec047'),(P,31973,'c480022336373fc028ebb10d96ee49f2a064df20fe5928a0643ab0faf5854787')]:
  assert p.stat().st_size==n and sha(p.read_bytes())==h
  paths[p.name]=dict(bytes=n,sha256=h)
 for f,n,h in re.findall(r'\| (MET-\S+zip) \| (\d+) \| (\w+) \|',P.read_text('utf8')):
  matches=[p for p in [*M.glob('*/'+f),d/f] if p.is_file() and not p.is_symlink() and sha(p.read_bytes())==h and p.stat().st_size==int(n)]
  assert matches,f
  with zipfile.ZipFile(matches[0]) as z:o,m,missing=scan(z,not files)
  paths[f]=dict(bytes=int(n),sha256=h,members=len(o),verified=len(o)-1,omitted=missing)
  for k in missing:
   p=M/'MET-01.2'/k
   if p.is_file():
    assert sha(p.read_bytes())==m[k],k
    support[k]=m[k]
   else:support[k]=None
  files.append(o)
 assert len(files)==7
 a,b,c,y,z,t,l=files
 assert c['variables.json']==t['catalogo_variables.json'] and sha(c['variables.json'])=='de22e89789c2e0bea329de282c88ba4107aea6a63ae7772a803762426b8aca78'
 assert z['consolidado.json']==t['consolidado.json']
 history=json.loads(z['consolidado.json']);prev=json.loads(l['conservados.json'])
 ids={r['id'] for r in prev if r['archivo']=='consolidado.json' and r['sha256']==sha(z['consolidado.json']) and r['estado']=='PASS'}
 assert len(prev)==749 and len(ids)==len(history)==722
 src={}
 for code,pack in zip(['2','3','3-EXP-02'],files):
  r=json.loads(pack['resultados.json'])
  for v in r.get('casos',r.get('subcasos')):
   key='/'.join([code,v.get('grupo',v.get('prueba')),v.get('caso',v.get('subcaso'))])
   src[key]=(v['esperado'],v['obtenido'],v.get('resultado',v['estado']))
 for k in ['corregido_PT.csv','corregido_EX.csv','PC.csv']:
  for v in csv.DictReader(io.StringIO(y[k].decode('utf-8-sig'))):
   src['4-EXP-02/'+v['id']+'/'+v['id']]=(v['esperado'],v['obtenido'],v['estado'])
 assert set(src)==ids
 for v in history:
  k='/'.join(v[j] for j in ['suite','grupo','caso'])
  assert dump(src[k])==dump([v['esperado'],v['obtenido'],v['estado']]) and v['estado']=='PASS',k
 return files,dict(inputs=paths,local02=support,catalog='MET-01.3-EXP-02/variables.json',python=sys.version,platform=platform.platform(),pause=True)

def inventory():
 out={};skip=collections.Counter()
 def walk(p):
  try:names=list(p.iterdir())
  except PermissionError:skip['restricted']+=1;return
  for a in names:
   if a==W:continue
   k=a.as_posix()
   if a.name in ('.git','.venv','venv','node_modules','__pycache__','.pytest_cache','.codex','.agents','.aws','.ssh','tmpva8h63pl','tmp01cpjlel'):skip['private/cache/restricted']+=1;continue
   if re.search(r'(?i)(^|/)\.env|oauth|authentic|credential|credencial|secret|token|passw|cookies?|session|\.pem$|\.key$|\.pfx$|\.db$|\.sqlite|\.jsonl$|\.har$|\.request|\.sent|\.received|(^|/)server.*\.json$',k):skip['sensitive/transport']+=1;continue
   try:
    st=a.lstat()
    if st.st_file_attributes&1024:skip['reparse']+=1;continue
    if stat.S_ISDIR(st.st_mode):walk(a)
    elif stat.S_ISREG(st.st_mode):
     with a.open('rb') as stream:out[sha(k.encode())]=[st.st_size,hashlib.file_digest(stream,'sha256').hexdigest()]
   except PermissionError:skip['restricted']+=1
 walk(Path('.'))
 return dict(files=out,excluded=skip)
def setup():
 import difflib
 assert Path.cwd().name=='StatsHub-MCP' and not os.path.lexists(W)
 files,info=inputs()
 before=inventory()
 W.mkdir()
 save('antes.json',before);print(len(before['files']),before['excluded'])
 deps={}
 for i,folder,keys in [(0,'2','registro.py motor.py'),(2,'3-EXP-02','perfiles.py util.py marco.py catalogo.py operaciones.py series.py nucleo.py variables.json'),(3,'4-EXP-02','base4.py motor4.py api4.py'),(6,'5-EXP-02-ADENDA','adaptar.py motor.py contexto.py fixtures.json objetivos.json')]:
  for k in keys.split():
   dst=W/'sandbox/methodology'/('MET-01.'+folder)/k
   dst.parent.mkdir(parents=True,exist_ok=True)
   b=files[i][k];dst.write_bytes(b);assert dst.read_bytes()==b
   deps[dst.relative_to(W).as_posix()]=sha(b)
   if k=='base4.py':
    src=b.decode('utf-8-sig');dst.with_suffix('.original').write_bytes(b)
    new='from pathlib import Path\nimport hashlib\n'+src[src.index('import os,sys,json'):]
    dst.write_text(new,encoding='utf8')
    (W/'bootstrap.diff').write_text(''.join(difflib.unified_diff(src.splitlines(True),new.splitlines(True),'base4.original','base4.py')),encoding='utf8')
    info['bootstrap']=sha(dst.read_bytes())
 save('entradas.json',info|dict(deps=deps))
 (W/'regresiones_conservadas.json').write_bytes(files[4]['consolidado.json'])
if __name__=='__main__':setup()

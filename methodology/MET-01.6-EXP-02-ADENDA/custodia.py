from pathlib import Path
import hashlib,os,sys,stat,unicodedata,json,zipfile,re,csv,io,platform,collections
M=Path('methodology');O=M/'MET-01.6';W=M/'MET-01.6-EXP-02';d=Path.home()/'Downloads';P=d/'MET-01.6-EXP-01_protocolo_experimental.md';N=d/'MET-01.6_especificacion_normativa.md'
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

import shutil,datetime
D=d/'MET-01.6-EXP-02_protocolo_correctivo.md'
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
T=W;W=M/'MET-01.6-EXP-02-ADENDA'
A=d/(W.name+'_protocolo_correctivo.md')
def sources():
 paths=json.loads((T/'entradas.json').read_bytes())['inputs'].copy()
 for name,h in zip([A.name,'MET-01.6-D_dictamen_original_transcripcion.md','MET-01.6-EXP-02_dictamen_auditoria_parcial.md','acta_CA-MCC10.json',T.name+'_evidencias_auditoria.zip'],['b897183703766ec821b515fc25ea22c4b0b0c0e07355936ce4aedefdc4abbdd5','12a7cf109b8b953c54d7f301b5adebb26cadac786df3c3eaa301c00a5ac47835','1a430ffaea90c4fe3017e1607cd6065afec69a0ab8c62ac6815aea5cac80b7a0','cbe3d024613eb4bddfba225dde58251ea1c6499db19a2090c685b1c269702d73','aafca45487ab29c08ecbec9c1ece4704c68668d7ea6ebb1e450766a8c6c65023']):
  paths[name]=dict(bytes=(T/name if (T/name).exists() else d/name).stat().st_size,sha256=h)
 resolved={}
 for name,v in paths.items():
  resolved[name]=next(p for p in [*M.glob('*/'+name),d/name] if p.is_file() and not p.is_symlink() and p.stat().st_size==v['bytes'] and sha(p.read_bytes())==v['sha256'])
 docs={};maps={};acts={}
 for i,r,act,n in [('uno',O,'acta_CA-MC12.json',41),('dos',T,'acta_CA-MCC10.json',48)]:
  a=json.loads((r/act).read_bytes());c=a.get('checks',a);p=r/a['archivo']
  assert p==resolved[p.name] and a['bytes']==p.stat().st_size and a['sha256']==sha(p.read_bytes()) and a.get('resultado',a.get('estado'))=='PASS'
  with zipfile.ZipFile(p) as z:b,_,_=scan(z)
  assert len(b)==n and c['manifest']==sha(b['manifest.json']) and c['manifest'] in A.read_text('utf8')
  if i=='dos':assert 'CA-MCC01' in a['salvedad']
  acts[act]=a;en=json.loads(b['entradas.json']);deps=en.get('dependencies',en.get('deps'))
  assert len(deps)==18
  for key,h in deps.items():
   q=r/key;raw=q.read_bytes()
   if key.endswith('base4.py'):
    assert sha(raw)==en['bootstrap'] and sha(next((O/'sandbox').rglob('base4.original')).read_bytes())==h
   else:assert sha(raw)==h
   b[key]=raw
  for key,raw in b.items():
   assert (r/key).read_bytes()==raw,key
  docs[i]=b;maps[i]={k:sha(v) for k,v in b.items()}
 b=docs['dos'];one=docs['uno']
 for k in ['fixtures.json','expectativas.json','regresiones_conservadas.json']:assert one[k]==b[k]
 for pack in [one,b]:
  seal=json.loads(pack['sello_oraculos.json'])
  for k,h in seal.get('hashes',seal).items():assert sha(pack[k])==h
 hist=b['regresiones_conservadas.json']
 for name,p in resolved.items():
  if name.startswith('MET-01.5') and name.endswith('zip'):
   with zipfile.ZipFile(p) as z:
    if 'adenda' in name:ids={v['id'] for v in json.loads(z.read('conservados.json')) if v['archivo']=='consolidado.json' and v['sha256']==sha(hist) and v['estado']=='PASS'}
    else:assert z.read('consolidado.json')==hist
 assert len(ids)==len(json.loads(hist))==722 and ids=={'/'.join(v[k] for k in ('suite','grupo','caso')) for v in json.loads(hist) if v['estado']=='PASS'}
 assert len(json.loads(b['resultados_correctivos.json']))==172 and len(json.loads(b['regresiones_directas.json']))==50
 assert sum(len(list(csv.DictReader(io.StringIO(b[k].decode())))) for k in ['mutaciones_correctivas.csv','mutaciones_anteriores.csv'])==9
 return docs,dict(paths=paths,refs=maps,actas=acts,python=sys.version,platform=platform.platform(),historicos=722,bootstrap=sha(one['bootstrap.diff']))
def refs():
 assert not list((W/'trabajo').iterdir())
 return {i:{p.relative_to(W/i).as_posix():sha(p.read_bytes()) for p in (W/i).rglob('*') if p.is_file()} for i in ('uno','dos')}
def setupA():
 assert Path.cwd().name=='StatsHub-MCP' and not os.path.lexists(W)
 docs,data=sources();inv=inventory()
 W.mkdir();(W/'trabajo').mkdir()
 for i,b in docs.items():
  for name,v in b.items():
   p=W/i/name;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(v)
 assert refs()==data['refs']
 save('fuentes.json',data);save('antes.json',inv)
 print(len(inv['files']),inv['excluded'],len(data['paths']))
if __name__=='__main__':setupA()

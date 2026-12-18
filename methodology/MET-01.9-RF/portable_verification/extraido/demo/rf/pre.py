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
def info():
 old=json.loads((O/'entradas.json').read_bytes())
 paths=old['inputs'].copy()
 for p,h in [(D,'5cdd795444b85f8684bc731392a147d6cf0c65e273a1e2fe7cf898deb4e7a9de'),(d/'MET-01.5_conclusion_aprobada.md','353360313f3e1b341333b040c62c2cc85fb5215b5162cd2fa77c163794a4ee71'),(d/'CONTINUIDAD_Lead_Sharp_Analyst_Football.md','b28de7f1a09dcec334ff19f7d9b850eaa08340a513550b46e7e7a659e0e5a4a2'),(O/'acta_CA-MC12.json','8210deb53d47d1e63e20dd7f9708bf9e75063c15b71118fc4c39be4dd6296748'),(O/'MET-01.6_evidencias_auditoria.zip','78dd65450571ec8f9710536fd79721c5da57f7aaebdd98235b1938cb9c61e099')]:
  paths[p.name]=dict(bytes=p.stat().st_size,sha256=h)
 for f,v in paths.items():
  assert any(p.is_file() and p.stat().st_size==v['bytes'] and sha(p.read_bytes())==v['sha256'] for p in [*M.glob('*/'+f),d/f]),f
 return dict(inputs=paths,python=sys.version,platform=platform.platform(),dependencies=old['deps'],bootstrap=old['bootstrap'],acta='Correspondencia verificada en prevalidación',limite='MET-01.2 ZIP 24/31. Catálogo cotejado mediante paquetes posteriores. Seis cotejos locales reportados.')
def setup():
 assert not os.path.lexists(W)
 data=info();inv=inventory()
 W.mkdir()
 save('inventario_antes.json',inv);save('entradas.json',data)
 for k,h in data['dependencies'].items():
  p=W/k;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(O/k,p)
  assert sha(p.read_bytes())==(data['bootstrap'] if k.endswith('base4.py') else h)
 for k in 'inicio.py colectivo.py ajuste.py ensayo.py transporte.py fixtures.json expectativas.json regresiones_conservadas.json'.split():
  shutil.copyfile(O/k,W/k)
  assert (W/k).read_bytes()==(O/k).read_bytes()
 print(len(inv['files']))
if __name__=='__main__':setup()

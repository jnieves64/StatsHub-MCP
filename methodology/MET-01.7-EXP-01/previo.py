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
   if a==J:continue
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
J=M/'MET-01.7-EXP-01';A=M/'MET-01.6-EXP-02-ADENDA';B=A/'faseB';E=A/'revision_RF';L=E/'copia';D=J/'rf'
import difflib
def put(k,v):
 with (J/k).open('x',encoding='utf8') as f:f.write(dump(v))
def read(k):return json.loads((J/k).read_bytes())
def inspect_sources():
 paths={}
 def verify(p,h):
  assert sha(p.read_bytes())==h,p.name
  paths[p.name]=dict(sha256=h,bytes=p.stat().st_size,origen='Downloads' if p.parent==d else p.as_posix())
 def archive(p,h):
  verify(p,h)
  with zipfile.ZipFile(p) as z:raw,man,_=scan(z,p.name.startswith('MET-01.2_'))
  paths[p.name]['manifest']=sha(raw['manifest.json'])
  return raw
 for name,h in [('MET-01.7_especificacion_y_ejecucion_unificada.md','430bf99f6a2eadd04d27c0e6d6c3dad525e10037c9f35f48fb10c82d11f41cc8'),('MET-01.6_conclusion_aprobada.md','876d157fa45aeb8e0c089bcb96da8929a3fcc24d0101e48b7915a94cb7088ff6'),('MET-01.5_conclusion_aprobada.md','353360313f3e1b341333b040c62c2cc85fb5215b5162cd2fa77c163794a4ee71'),(N.name,'919abea6e6f30976d4609791c2027db3019a1244a59bc830b91e4c3fd0fec047')]:verify(d/name,h)
 rf=archive(E/(A.name+'_RF_evidencias_auditoria.zip'),'885f6c75ff5869b75807fea0fc6cdf5769d11cfaecf167624e706f5e0e259bac')
 b=archive(B/(A.name+'_evidencias_auditoria.zip'),'baf80da78753c3611b6cfc2d04559bbcdb569753842e1620c94e22c23bd80407')
 p=E/'acta_verificacion_RF.json';verify(p,'b40420e91c88c951d43023fc227babc0f0d2d7038c6f0d04061c26b752b03c43')
 act=json.loads(p.read_bytes())
 assert act['sha256']==paths[act['archivo']]['sha256'] and act['bytes']==paths[act['archivo']]['bytes'] and act['manifest']==sha(rf['manifest.json']) and act['verificacion']=='PASS'
 old=json.loads((A/'fuentes.json').read_bytes())['paths']
 def archived(name):return archive(next(M.glob('*/'+name)),old[name]['sha256'])
 packs=[archived(n) for n in ['MET-01.2_evidencias_auditoria.zip','MET-01.3-EXP-02_evidencias_auditoria.zip','MET-01.4-EXP-02_evidencias_auditoria.zip','MET-01.5-EXP-02_adenda_evidencias.zip']]
 hist=b['historico/regresiones_conservadas.json']
 assert len({(v['suite'],v['grupo'],v['caso']) for v in json.loads(hist) if v['estado']=='PASS'})==722
 assert len({x['id'] for x in json.loads(packs[-1]['conservados.json']) if x['sha256']==sha(hist) and x['archivo']=='consolidado.json'})==722
 assert sha(packs[1]['variables.json'])=='de22e89789c2e0bea329de282c88ba4107aea6a63ae7772a803762426b8aca78'
 assert '745f29be32be4d8c8d0e280faeb57cc7e1d151acce135113bd9459ae6a4a2a33'==paths['MET-01.5-EXP-02_adenda_evidencias.zip']['sha256']
 deps={}
 for k,h in json.loads(rf['copia.json']).items():
  if not (k.startswith('sandbox/') or k in ('transporte.py','colectivo.py','ajuste.py','pre.py')):continue
  v=(L/k).read_bytes()
  if k in ('colectivo.py','ajuste.py'):
   before=b['motor/'+k];assert sha(before)==h and rf['motor/'+k]==v
   patch=''.join(difflib.unified_diff(before.decode().replace('\r\n','\n').splitlines(True),v.decode().replace('\r\n','\n').splitlines(True),'faseB/'+k,'RF/'+k))
   assert patch==rf['diff/'+k+'.diff'].decode()
  else:assert sha(v)==h
  if k=='transporte.py':assert v==b['motor/'+k]
  if k.startswith('sandbox/'):
   src=packs['2345'.index(k.split('MET-01.')[1][0])][Path(k).name]
   if k.endswith('base4.py'):assert sha(v)==json.loads((T/'entradas.json').read_bytes())['bootstrap'] and src==next((O/'sandbox').rglob('base4.original')).read_bytes()
   else:assert v==src,k
  deps[k]=v
 assert len(deps)==22
 return dict(paths=paths,dependencies={k:sha(v) for k,v in deps.items()},history=sha(hist),python=sys.version,platform=platform.platform(),limit='MET-01.2 ZIP 24/31. Catálogo binario vía .3 EXP-02. 722 antecedentes documentales.'),deps
def prepare():
 assert not os.path.lexists(J)
 info,deps=inspect_sources();before=inventory()
 J.mkdir()
 put('entradas.json',info);put('antes.json',before)
 for k,v in deps.items():
  p=D/k;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(v);assert p.read_bytes()==v
 print(len(before['files']),len(deps))
if __name__=='__main__':prepare()

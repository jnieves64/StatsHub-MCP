from pathlib import Path
import hashlib
D=Path.home()/'Downloads'
docs=[D/'MET-01.4_especificacion_normativa.md',D/'MET-01.4-EXP-01_protocolo_experimental.md']
for p,n,h in zip(docs,[13843,12384],['274d5a370c018c3a52fa8b51e04df47b9519cdbcd3ed7a7fc45ea01ab0348370','8cbb8607330fd48402336e13f12acfb1f67d96ad8d549a8f14d51e0dee39830f']):
 b=p.read_bytes();print(len(b),hashlib.sha256(b).hexdigest());assert len(b)==n and hashlib.sha256(b).hexdigest()==h
import os,sys,json,csv,re,stat
R=Path.cwd()
M=R/'methodology'
A,B,C,X=[M/('MET-01.'+i) for i in ('2','3','3-EXP-02','4')]
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False,default=str),encoding='utf8')
def table(p,rows):
 with Path(p).open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def inventory():
 out={};skip={}
 def walk(d):
  for p in d.iterdir():
   if p==X:continue
   k=p.relative_to(R).as_posix()
   if p.name in ('.venv','__pycache__','.git','.pytest_cache','tmpva8h63pl'):skip[k]='entorno, caché técnica o temporal restringido';continue
   if re.search(r'(?i)(^|/)(\.env|\.aws|\.ssh|\.codex)|credential|credencial|secret|token|password|cookies?|session|\.pem$|\.pfx$|\.key$|\.p12$|\.db$|\.sqlite|\.jsonl$|\.(request|sent|received)\.json$|(^|/)server[^/]*\.json$',k):
    skip[sha(k.encode())]='posible credencial o transporte';continue
   st=p.lstat()
   if st.st_file_attributes&1024:skip[k]='reparse';continue
   if stat.S_ISDIR(st.st_mode):walk(p)
   else:
    with p.open('rb') as f:out[k]=hashlib.file_digest(f,'sha256').hexdigest()
 walk(R)
 return dict(archivos=out,exclusiones=skip)
def deps():
 m={}
 for d,ct in zip((A,B,C),(205,260,187)):
  h=load(d/'manifest.json')
  for n,v in h.items():assert sha((d/n).read_bytes())==v,n
  r=load(d/'resultados.json');assert len(r.get('casos',r.get('subcasos')))==ct
  m[d.name]=sha((d/'manifest.json').read_bytes())
 assert load(A/'catalogo_variables.json')==load(C/'variables.json') and len(load(C/'variables.json'))==64
 return m
if __name__=='__main__':
 assert not X.exists()
 h=deps()
 inv=inventory()
 X.mkdir()
 save(X/'antes.json',inv);save(X/'entradas_hash.json',dict(documentos={p.name:sha(p.read_bytes()) for p in docs},dependencias=h))
 print(len(inv['archivos']),len(inv['exclusiones']))

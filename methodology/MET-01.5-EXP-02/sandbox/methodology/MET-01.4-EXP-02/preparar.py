from pathlib import Path
import hashlib
D=Path.home()/'Downloads'
docs=[D/'MET-01.4_especificacion_normativa.md',D/'MET-01.4-EXP-01_protocolo_experimental.md']
for p,n,h in zip(docs,[13843,12384],['274d5a370c018c3a52fa8b51e04df47b9519cdbcd3ed7a7fc45ea01ab0348370','8cbb8607330fd48402336e13f12acfb1f67d96ad8d549a8f14d51e0dee39830f']):
 b=p.read_bytes();print(len(b),hashlib.sha256(b).hexdigest());assert len(b)==n and hashlib.sha256(b).hexdigest()==h
import os,sys,json,zipfile,shutil,collections
M=Path('methodology'); A,B,C,X,Y=[M/('MET-01.'+i) for i in ['2','3','3-EXP-02','4','4-EXP-02']]
assert not os.path.lexists(Y)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
p=X/'MET-01.4_evidencias_auditoria.zip'
assert p.stat().st_size==854720 and sha(p.read_bytes())=='e5b6f18cf9b564870f6928cea9bbb0047ae89d04a7d2e953aa4a192727fd13b6'
with zipfile.ZipFile(p) as z:
 assert z.testzip()==None and sorted(z.namelist())==sorted([*read(X/'manifest.json'),'manifest.json'])
 for n in z.namelist():assert z.read(n)==(X/n).read_bytes()
for d in [A,B,C,X]:
 m=read(d/'manifest.json')
 for n,v in m.items():
  b=(d/n).read_bytes();assert (dict(sha256=sha(b),bytes=len(b)) if d==X else sha(b))==v,n
 print(d,len(m))
contracts=read(C/'variables.json')
assert len(contracts)==64 and contracts==read(A/'catalogo_variables.json')

def inventory():
 return {str(p.relative_to(M).as_posix()):sha(p.read_bytes()) for d in [A,B,C,X] for p in d.rglob('*') if not set(p.parts)&{'.venv','__pycache__','tmpva8h63pl'} and not p.lstat().st_file_attributes&1024 and p.is_file()}
inv=inventory()
Y.mkdir()
(Y/'antes.json').write_text(json.dumps(inv,sort_keys=True),encoding='utf8')
(Y/'entradas.json').write_text(json.dumps({v.name:dict(bytes=v.stat().st_size,sha256=sha(v.read_bytes())) for v in docs+[p]}),encoding='utf8')
for n in 'motor4.py api4.py base4.py ensayo.py mutar.py historico.py oraculo.py oraculos.json congelado.json fixtures.json aplicabilidad.csv'.split():
 shutil.copyfile(X/n,Y/n)
 assert sha((Y/n).read_bytes())==read(X/'manifest.json')[n]['sha256']
print(len(inv))
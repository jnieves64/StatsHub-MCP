from pathlib import Path
import hashlib,os,sys,json,zipfile,shutil,re
M=Path('methodology')
T=M/'MET-01.5-EXP-02';A=M/'MET-01.5-EXP-02-ADENDA'
P=Path.home()/'Downloads/MET-01.5-EXP-02_adenda_cierre.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def save(k,v):(A/k).write_text(json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False,default=str),encoding='utf8')
def inventory():
 assert P.stat().st_size==6832 and sha(P)=='1b31e0b2366cf965fc724bbc88ba23b45674e7b57598c108f95e3e43fd5d9200'
 old=read(T/'antes.json')
 assert old==read(T/'despues.json')
 docs=old['inputs']|{P.name:sha(P)}
 paths=old['protected']
 for k,h in re.findall(r'\| (MET-\S+) \| ([0-9a-f]{64}) \|',P.read_text('utf8')):
  p=(T if k.endswith('.zip') else P.parent)/k
  assert sha(p)==h
  docs[k]=h
  if k.endswith('.zip'):pack=p
 for k,h in docs.items():
  p=P.parent/k if k.endswith('.md') else M/k.split('_')[0]/k
  assert sha(p)==h,k
 assert pack.stat().st_size==115282
 with zipfile.ZipFile(pack) as a:
  v=json.loads(a.read('manifest.json'))
  assert len(v)==43 and a.testzip() is None and sorted(a.namelist())==sorted([*v,'manifest.json'])
  for k,h in v.items():assert sha(T/k)==h and a.read(k)==(T/k).read_bytes(),k
  assert a.read('manifest.json')==(T/'manifest.json').read_bytes()
 for k,h in paths.items():assert sha(M/k)==h,k
 for p in T.iterdir():
  if p.is_file():paths[p.relative_to(M).as_posix()]=sha(p)
 for k,h in read(T/'congelado.json').items():assert sha(T/k)==h
 for k,h in read(T/'sello.json').items():assert sha(T/k)==h
 return dict(files=paths,inputs=docs)
def prepare():
 assert not os.path.lexists(A)
 v=inventory()
 print(len(v['files']))
 A.mkdir()
 save('antes.json',v)
 for k in 'adaptar.py motor.py contexto.py inicio.py pre.py casos.py prueba.py fixtures.json esperados.json pc.json'.split():
  shutil.copyfile(T/k,A/k);assert sha(T/k)==sha(A/k)
 for k,h in v['files'].items():
  if k.startswith('MET-01.5') or not k.endswith(('.py','.json','.txt','.csv')):continue
  p=A/'sandbox/methodology'/k;p.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(M/k,p);assert sha(p)==h
if __name__=='__main__':prepare()

from pathlib import Path
import sys,hashlib,zipfile,json,shutil,os,re
Z=Path('methodology/MET-01.5');T=Z.parent/'MET-01.5-EXP-02';Y=Z.parent/'MET-01.4-EXP-02'
P=Path.home()/'Downloads/MET-01.5-EXP-02_protocolo_correctivo.md'
def digest(b):return hashlib.sha256(b).hexdigest()
def sha(p):return digest(p.read_bytes())
def load(p):return json.loads(p.read_bytes())
def save(k,v):(T/k).write_text(json.dumps(v,ensure_ascii=False,sort_keys=True,default=str,allow_nan=False),encoding='utf8')
def inspect():
 assert len(P.read_bytes())==13855 and sha(P)=='4b13ea04ed5050e0e53257f2cffcf2c0f69d01db03ff626e523678df8fcc8812'
 inputs={P.name:sha(P)};packs=[]
 for k,h in re.findall(r'\| (MET-[^ ]+) \| ([0-9a-f]{64}) \|',P.read_text('utf8')):
  p=(P.parent if k.endswith('.md') else Y if '1.4-' in k else Z)/k
  assert sha(p)==h,k
  inputs[k]=h
  if k.endswith('.zip'):
   with zipfile.ZipFile(p) as a:
    v=json.loads(a.read('manifest.json'));assert a.testzip()==None and sorted(a.namelist())==sorted([*v,'manifest.json'])
    for f,d in v.items():assert digest(a.read(f))==(d['sha256'] if isinstance(d,dict) else d)
    packs.append({f:a.read(f) for f in a.namelist()})
    print(k,p.stat().st_size,len(v))
    if len(packs)<3:assert (p.stat().st_size,len(v))==[(94569,40),(145819,51)][len(packs)-1]
 assert len(inputs)==6
 a,b,y=packs
 assert {k[8:]:v for k,v in b.items() if k.startswith('inicial/')}==a
 for src,files in [(Z,a),(Y,y),(Z/'continuacion',{k:v for k,v in b.items() if not k.startswith('inicial/')})]:
  for k,v in files.items():assert (src/k).read_bytes()==v,k
 before=load(Z/'antes.json')
 assert before==load(Z/'despues.json')==json.loads(b['final.json'])
 for k,v in before.items():assert sha(Z.parent/k)==v,k
 for k,v in before.items():
  if k.endswith(('.py','.json','.txt','.csv')) and '/'+k.split('/')[-1] in ['/variables.json','/catalogo_variables.json','/inventario.json','/principios_originales.csv'] or k.endswith('.py'):
   assert sha(Z/'sandbox/methodology'/k)==v,k
 assert len(load(Z.parent/'MET-01.2/catalogo_variables.json'))==64
 for k,v in load(Z/'sello.json').items():assert sha(Z/k)==v
 for p in [*Z.glob('*.*'),*(Z/'continuacion').glob('*.*')]:
  if p.is_file():before[p.relative_to(Z.parent).as_posix()]=sha(p)
 return dict(protected=before,inputs=inputs)
def setup():
 v=inspect()
 assert not os.path.lexists(T)
 T.mkdir()
 save('antes.json',v)
 for k in 'motor.py adaptar.py contexto.py prueba.py matriz.py inicio.py pre.py esperados.json fixtures.json plan.json traza.json sello.json oraculo.py'.split():
  shutil.copyfile(Z/k,T/k);assert sha(T/k)==sha(Z/k)
 for k in v['protected']:
  if k.startswith('MET-01.5') or not k.endswith(('.py','.json','.txt','.csv')):continue
  p=T/'sandbox/methodology'/k;p.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(Z.parent/k,p);assert sha(p)==v['protected'][k]
if __name__=='__main__':setup()

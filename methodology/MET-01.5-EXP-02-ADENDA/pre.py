from pathlib import Path
import sys,os,hashlib,json,shutil,platform,re
Z=Path(__file__).resolve().parent
root=Z.parent
stages=['MET-01.'+k for k in ('2','3','3-EXP-02','4','4-EXP-02')]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(k,v):(Z/k).write_text(json.dumps(v,ensure_ascii=False,sort_keys=True,default=str,allow_nan=False),encoding='utf8')
def load(p):return json.loads(p.read_bytes())
def inventory():
 out={}
 for k in stages:
  a=root/k
  files=load(a/'manifest.json')
  for f,h in files.items():
   assert sha(a/f)==(h['sha256'] if isinstance(h,dict) else h),f
  for f in [*files,'manifest.json',*(p.name for p in a.glob('*.zip'))]:
   out[(a/f).relative_to(root).as_posix()]=sha(a/f)
 return out
if __name__=='__main__':
 D=Path.home()/'Downloads'
 norms=['MET-01.5_especificacion_normativa.md','MET-01.5-EXP-01_protocolo_experimental.md']
 for f,size,h in zip(norms,[97110,14259],['561ef22cbc1922ffeec6c512940e1d9b01430d680648d45a6af5b76053e8990a','85bdcdea2d59914a76e1498940c5ced1f05e137da485a1372be68138be4268f8']):
  assert sha(D/f)==h and (D/f).stat().st_size==size
 before=inventory()
 if 'post' in sys.argv:
  save('despues.json',before);assert before==load(Z/'antes.json');sys.exit()
 save('antes.json',before)
 save('entorno.json',dict(python=sys.version,so=platform.platform(),cpu=platform.processor(),hilos=os.cpu_count(),semilla=1501,documentos={k:sha(D/k) for k in norms},alcance='Miembros de cinco manifiestos, manifiestos y ZIP raíz. Excluidos entornos, cachés, temporales, copias de trabajo y archivos no declarados.'))
 for f,h in before.items():
  if f.endswith('.zip'):continue
  p=Z/'sandbox'/'methodology'/f
  p.parent.mkdir(exist_ok=True,parents=True)
  shutil.copyfile(root/f,p);assert sha(p)==h
 n,t=[(D/k).read_text('utf8') for k in norms]
 trace={'EP-03.07':['B03/B05','PT09, PT14']}
 for fam,l,r,b,pt in re.findall(r'\| EP-(\d+)\.(\d+)–(\d+) \| (.*?) \| (.*?) \|',n):
  for j in range(int(l),int(r)+1):trace[f'EP-{fam}.{j:02}']=[b,pt]
 for prefix,tests in [('PE-','02 03 04 11 06 09 13 EX03 23 14 10 16 20 21 22 25 27 28 29 30'),('IM-EP','01 02 04 05 11 13 08 07 15 14 10 16 19 20 22 26 28 30'),('CD-','24 '*8)]:
  for i,j in enumerate(tests.split(),1):
   k=prefix+f'{i:02}';trace[k]=[next(x.split('|')[2].strip() for x in n.splitlines() if x.startswith('| '+k+' ')),('PT' if j.isdigit() else '')+j]
 assert len(trace)==106,len(trace)
 save('traza.json',trace)
 save('plan.json',[x for x in t.splitlines() if x.startswith(('| FE-','| PT','EX','MUT','| CA-'))])
 print(len(before))

from base4 import *
import subprocess,shutil
src=X.parent/'MET-01.4'
def job(mode,cmd):
 subprocess.run([sys.executable,'-I','-B','-S','-X','utf8',str(X/'lanzar.py'),'regresar.py',mode,cmd],check=True)
def prepare(mode):
 target=X/('_'+mode)
 target.mkdir(exist_ok=True)
 for name in ('motor4.py','api4.py','ensayo.py','mutar.py','oraculo.py','oraculos.json','fixtures.json','congelado.json','aplicabilidad.csv'):
  path=(src if mode=='original' else X)/name
  if mode=='original':assert sha(path.read_bytes())==load(src/'manifest.json')[name]['sha256']
  shutil.copyfile(path,target/name)
 return target
if len(sys.argv)==2:
 mode=sys.argv[1]
 target=prepare(mode)
 for branch in ('A','B','M'):job(mode,branch)
 a,b=[load(target/(k+'.json')) for k in 'AB']
 assert a['pid']!=b['pid'] and a['hash']==b['hash']
 if mode=='original':assert a['hash']==load(src/'proceso_A.json')['hash']
 for n in ('PT','EX','MUT'):
  path=target/('resultados_'+n+'.csv')
  with path.open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
  assert all(v['estado']=='PASS' for v in rows)
  shutil.copyfile(path,X/(mode+'_'+n+'.csv'))
 save(X/(mode+'_procesos.json'),[a,b])
else:
 import base4
 folder=X/('_'+sys.argv[1]);base4.X=folder
 sys.path.insert(0,str(folder))
 import ensayo,motor4
 if sys.argv[2]=='M':import mutar
 else:
  tests,extra,h=ensayo.suite(motor4)
  name=sys.argv[2]
  save(folder/(name+'.json'),dict(hash=h,pid=os.getpid()))
  if name=='B':
   other=load(folder/'A.json')
   extra.append(other['hash']==h and other['pid']!=os.getpid())
   assert ensayo.report('PT',tests)&ensayo.report('EX',extra)

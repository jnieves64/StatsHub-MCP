from pre import *
import importlib.util
from fractions import Fraction as F
from datetime import datetime,timedelta,timezone
from copy import deepcopy
root=W.resolve()/'sandbox'
dirs=[root/'methodology'/('MET-01.'+x) for x in ('2','3-EXP-02','4-EXP-02','5-EXP-02-ADENDA')]
def boot():
 saved=Path.cwd()
 try:
  os.chdir(root)
  sys.path[:0]=[str(dirs[i]) for i in (3,2,0)]
  spec=importlib.util.spec_from_file_location('dominio2',dirs[0]/'motor.py')
  mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
  import api4,motor4,adaptar,contexto
  return mod,api4,motor4,adaptar,contexto
 finally:os.chdir(saved)
dom,api,m,ep,esc=boot()
cat=m.prior.contracts
B,I,N='INVALID','INCOMPLETE','NOT_APPLICABLE'
cut='2026-01-10T12:00:00Z';start='2026-01-10T18:00:00Z';known='2026-01-01T00:00:00Z'
def uid(x):return sha(dump(x).encode())
def objective(**kw):
 return dict(team='A',rival='B',league='L',season='S',game='M0',home=True,period='REG',mode='original',contract='1.0',unit='TEAM_MATCH',var='OFF-01',asof='AS_KNOWN',start=start,cut=cut,available=cut,scale='equipo-encuentro')|kw
def validate(o):
 for key in objective():
  x=o.get(key)
  if x in (None,'','UNKNOWN'):return I
  if key=='home':
   if type(x)!=bool:return B
  elif type(x)!=str or not x.strip():return B
 if o['scale']!='equipo-encuentro':return B
 try:
  for key in ('available','start','cut'):m.utc(o[key])
 except (TypeError,ValueError):return B
 if o['team']==o['rival'] or o['unit']!='TEAM_MATCH' or o['mode']!='original' or o['asof'] not in ('AS_KNOWN','UNVERIFIED','RETROSPECTIVE'):return B
 if m.utc(o['cut'])>=m.utc(o['start']):return B
 if m.utc(o['available'])>m.utc(o['cut']):return I
 c=cat.get(o['var'])
 if not c or 'equipo-encuentro' not in c['observacion'] or o['contract']!=c['version'] or o['period'] not in c['periodos']:return B
 return 'VALID'
def history(values,weights=None,first=1,producer='A',prefix='M',origin=known,variable='OFF-01'):
 rs=[]
 for j,x in enumerate(values):
  n=first+j;end=datetime.fromisoformat(origin)+timedelta(days=n-1,hours=20)
  rs.append(dict(var=variable,season='S',contract='1.0',unit='TEAM_MATCH',mode='original',stat=cat[variable]['unidad'],id=prefix+str(n),producer=producer,value=x,weight=1 if weights is None else weights[j],end=end.isoformat(),available=(end+timedelta(hours=1)).isoformat(),meta_time=end.isoformat(),revision=1,source='sintético',state='NULL' if x is None else 'ZERO' if x==0 else 'OBSERVED',period='REG',league='L',f1='MATCH'))
 return rs
def signal(o,rows,frame,side='P',mirror=False,window=None,via=True,origin=known):
 state=validate(o)
 if state!='VALID':return state
 if frame is None:return I
 if not frame:return N
 if side=='C' and not mirror:return I
 entity={'P':o['team'],'C':o['rival'],'b':'población L'}[side]
 data=[];limit=m.utc(o['cut'])
 for r in rows:
  if not r.get('available'):return I
  try:available=m.utc(r['available'])
  except (TypeError,ValueError):return B
  if available>limit:continue
  if not r.get('end'):return I
  if m.utc(r['end'])>=limit:continue
  for key in ('season','contract','unit','mode','period','id','producer','revision','source','state','stat','league','var'):
   if r.get(key) in ('',None,'UNKNOWN'):return I
  if r['var']!=o['var']:return B
  if any(r[key]!=o[key] for key in ('season','contract','unit','mode','period','league')) or r['stat']!=cat[o['var']]['unidad']:return B
  if r['state'] in ('OBSERVED','ZERO'):
   x=r['value'];kind=cat[o['var']]['naturaleza']
   if type(x) not in (int,float,F) or not 0<=x<float('inf') or kind=='conteo' and type(x)!=int or kind=='proporción' and x>1:return B
   if (x==0)!=(r['state']=='ZERO'):return B
  if r['id']==o['game'] or r['period']!=o['period'] or r.get('mode',o['mode'])!=o['mode']:return B
  if not r.get('meta_time') or m.utc(r['meta_time'])>limit:return I
  if r['league']!=o['league'] or side=='P' and r['producer']!=o['team']:return B
  if side=='C' and (r['producer']==entity or r.get('against')!=entity):return B
  if r['weight'] is None:return I
  try:m.num(r['weight'])
  except ValueError:return B
  data.append(m.obs(r['id'],r['value'],r['end'],entity=entity,var=r['var'],period=r['period'],unit=r['unit'],avail=r['available'],rev=str(r['revision']),order=r['revision'],source=r['source'],f1=r['f1'],state=r['state'],meta={k:[r[k],r['meta_time']] for k in ['producer','weight','league']}))
 if not data:return I
 c=m.cfg(entity=entity,var=o['var'],period=o['period'],unit=o['unit'],cut=o['cut'],start=origin,frame_time=origin,axis='MATCH',asof=o['asof'],objective=side+' '+o['game'])
 if c['asof']=='RETROSPECTIVE':c['extract']=o['cut']
 if window:c.update(window='EXPECTED',n=window)
 try:
  u=m.universe(data,frame,c)
  weights={i:r['meta']['weight'] for i,r in u['data'].items()}
  c.update(weight='generic',factors=[weights],factor_time=origin)
  if via:s=api.Universe.build(data,frame,c).materialize(c)
  else:
   s=m.sample(u,c);s['perfil']=m.integrate(s)
 except ValueError as err:return I if str(err)==I else B
 sets=s['sets'];w=s['weights'];vs=sets['VS']
 if not vs or not sum(w['raw']):return N
 if w['estado']!='VALID':return w['estado']
 a=s['selected']
 events={a[i]['meta']['producer']+'/'+i:[a[i]['rev'],a[i]['value'],a[i]['state']] for i in sets['S']}
 return dict(branch=side,objective=o,mirror=mirror,sample=s['sample_id'],config=s['config_id'],profile=s['perfil'],sets=sets,events=events,valid_events={k:v for k,v in events.items() if k.split('/')[-1] in vs},weights=w,observations=a,coverage=s['coverage'],value=w['mean'],n=len(vs),excluded=s['reject'],filter=s['trace'])
def exposure():
 f=json.loads((dirs[3]/'fixtures.json').read_bytes())
 def make(k,v):
  t=f'2026-01-0{k+1}T20:00Z'
  return ep.row(str(k),*v,end=t,available=t,frame_time='2025-12-01T00:00Z')
 rs=[make(i,v) for i,v in enumerate(f['production'])]
 def run(x):return ep.integrated(x,list('0123'),cut=cut)
 a=run(rs)
 missing=[]
 for field in ['unit','conv']:
  x=deepcopy(rs);x[0].pop(field)
  if field=='unit':x[0]['t']=3600
  missing.append(run(x)['diagnostics'])
 fut=rs[0]|dict(x=100,revision=2,available='2026-01-11T00:00Z',frame_time='2026-01-11T00:00Z')
 rows=[ep.row(i,'S',x,t,precision=tag[0] if tag else 'exact',unit='min',conv='nominal') for i,(x,t,*tag) in zip('ABCD',f['pairs'])]
 g=ep.estimate(rows,list('ABCD'),convention='nominal')
 return dict(fe7=[''.join(g['pairs']),sum(g['originals'][k]['x'] for k in g['pairs']),g['minutes'],g['es'][4],g['coverage'],g['excluded_x'],g['excluded_m']],fe5=a['diagnostics']['es'],future=a==run(rs+[fut]),missing=missing,source=a['sample'],pairs=g)

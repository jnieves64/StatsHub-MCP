"""API sintética de volumen individual. Las fracciones de salida son cadenas exactas."""
from pathlib import Path
import sys,math,json,hashlib
from copy import deepcopy
from fractions import Fraction as F
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'rf'))
import pre
pre.W=root/'rf'
import colectivo as rf
m=rf.m;ep=rf.ep;cat=rf.cat
B,I,N=rf.B,rf.I,rf.N
L0='1.0.0'
def clean(v):
 if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [clean(x) for x in v]
 if type(v)==F:return str(v)
 if type(v)==float and not math.isfinite(v):return {'invalid_number':str(v)}
 return v
def uid(x):return rf.uid(clean(x))
def number(x):return type(x) in (int,float,F) and (type(x)!=float or math.isfinite(x)) and x>=0
def frac(x):return F(str(x))
def when(s,cut):
 if s in (None,''):return I
 try:return I if m.utc(s)>m.utc(cut) else None
 except (TypeError,ValueError,OverflowError):return B
CONTEXT_KEYS = ('player','team','game','league','season','regime','contract','var','period','mode')
def context_error(q,o):
 if not isinstance(q,dict):return I
 if any(key in q and q[key]!=o[key] for key in CONTEXT_KEYS):return B

def evidence(q,o):
 if not isinstance(q,dict):return I
 return when(q.get('available'),o['cut']) or context_error(q,o) or (None if q.get('source') else I)
def canon(a):
 a=deepcopy(a)
 if isinstance(a.get('sample'),dict) and isinstance(a['sample'].get('rows'),list):a['sample']['rows'].sort(key=uid)
 return a
def matrix():
 for k,c in cat.items():
  for j in range(1,6):
   if 'jugador-encuentro' not in c['observacion']:s,why=N,'unidad exclusivamente colectiva'
   elif k.startswith('EXP-'):s,why='CONTEXT','participación, rol o exposición'
   elif c['naturaleza']=='proporción':
    s,why=(N,'sin proyección temporal, cuota ni factor') if j in (2,3,4) else ('CONDITIONAL','pares DIS-02/DIS-01' if k=='DIS-04' else 'elegibilidad y base de portería pendientes')
   elif c['naturaleza']=='modelo':
    s,why=(N,'sin partición de conteos') if j==3 else ('CONDITIONAL','modelo fuente y escala. Solo histórico habilitado')
   else:
    s='DIRECT' if j==1 else 'CONDITIONAL'
    why=['apariciones válidas','pares exactos y tasa constante','partición sumable y referencia compatible','factor o prior acreditado','pesos y estimando común'][j-1]
   yield dict(variable=k,version=c['version'],unit=c['unidad'],model=f'MI-{j:02}',status=s,reason=why)
class Reject(Exception):pass
def require(ok,status=B):
 if not ok:raise Reject(status)
def identity(o):
 require(isinstance(o,dict))
 for key in 'player team rival game league season var period unit mode contract cut start asof role regime'.split():
  require(o.get(key),I);require(isinstance(o[key],str))
 require(type(o.get('home'))==bool and o['team']!=o['rival'] and o['var'] in cat and o['regime'] in ('S','B','ALL'))
 require(o['asof'] in ('AS_KNOWN','RETROSPECTIVE','UNVERIFIED') and o['mode']=='original' and o['unit']=='PLAYER_MATCH')
 require(not any(k in o for k in ('minutes','score','events','lineup','actual')))
 require(m.utc(o['cut'])<m.utc(o['start']))
 c=cat[o['var']]
 require(o['contract']==c['version'] and o['period'] in c['periodos'])
 require('jugador-encuentro' in c['observacion'] and not o['var'].startswith('EXP-'),N)
 return c
def select(o,s,c,diag):
 require(isinstance(s,dict) and isinstance(s.get('frame'),list) and isinstance(s.get('rows'),list),I)
 frame=s['frame'];require(o['game'] not in frame and len(set(frame))==len(frame))
 err=when(s.get('available'),o['cut']);require(not err,err)
 data=[];pool={};excluded=diag['excluded'];future=0
 for row in s['rows']:
  require(isinstance(row,dict))
  av=row.get('available');require(av,I)
  if m.utc(av)>m.utc(o['cut']): # FUTURE
   future+=1;continue
  require(row.get('id')!=o['game'])
  require(row.get('end'),I)
  if m.utc(row['end'])>=m.utc(o['cut']):future+=1;continue
  require(row['id'] in frame and type(row.get('revision'))==int and row['revision']>=1)
  for k in ('player','team','league','season','var','period','mode','contract','unit'):
   require(row.get(k)!=None,I);require(row[k]==o[k])
  require(row.get('source') and row.get('meta_time'),I)
  require(m.utc(row['meta_time'])<=m.utc(o['cut']),I)
  key=(row['id'],row['revision']);require(key not in pool or pool[key]==row)
  pool[key]=row
 diag['future_excluded']=future
 for (i,rev),r in pool.items():
  z=r['z'];require(z in ('S','B','U','N','Q'))
  x=r.get('x');state=r['state']
  if o['var']=='GK-06' and state in ('OBSERVED','ZERO') and not rf.dom.dominio('proporción',x):
   diag.setdefault('domain_errors',{})[i]=B
   excluded[i]=B
   continue
  if state in ('OBSERVED','ZERO'):
   require(number(x) and (x==0)==(state=='ZERO'))
   if c['naturaleza']=='conteo':require(type(x)==int)
   if c['naturaleza']=='proporción':require(x<=1)
  else:require(state in ('NULL','ABSENT','NOT_APPLICABLE','INVALID') and x==None)
  if z in ('U','N'):require(x in (0,None) and r.get('t') in (0,None))
  require(number(r.get('w')))
  active=z in ('S','B') and r.get('role')==o['role'] and o['regime'] in (z,'ALL')
  data.append(m.obs(i,x,r['end'],entity=o['player'],var=o['var'],unit=o['unit'],period=o['period'],mode=o['mode'],contract=o['contract'],state=state,order=rev,rev=str(rev),avail=r['available'],source=r['source'],f1='MATCH' if active else 'NO_MATCH',meta={'role':[r.get('role'),r['meta_time']]}))
 cfg=m.cfg(entity=o['player'],var=o['var'],period=o['period'],contract=o['contract'],mode=o['mode'],axis='MATCH',cut=o['cut'],frame_time=s['available'],start=s['available'],objective=uid(o),asof=o['asof'])
 if o['asof']=='RETROSPECTIVE':cfg['extract']=o['cut']
 u=m.universe(data,frame,cfg)
 sel={i:pool[i,int(v['rev'])] for i,v in u['data'].items()}
 for i,r in sel.items():
  if r['z'] not in ('S','B'):excluded[i]=r['z']
  elif r['role']!=o['role'] or o['regime'] not in ('ALL',r['z']):excluded[i]='rol/régimen'
  elif r['x']==None:excluded[i]=r['state']
 if not sel:
  diag.update(excluded={i:'ABSENT' for i in frame},history_status=I)
  return []
 cfg.update(weight='generic',factors=[{i:r['w'] for i,r in sel.items()}],factor_time=s['available'])
 sample=rf.api.Universe.build(data,frame,cfg).materialize(cfg)
 ids=sample['sets']['VS'];rows=[sel[i] for i in ids]
 require(all(r['z'] in ('S','B') and r['role']==o['role'] and r['id']==i for i,r in zip(ids,rows)))
 for i in frame:
  if i not in sel:excluded[i]='ABSENT'
 diag.update(ids=ids,coverage=sample['coverage'],sets=sample['sets'],sample_id=sample['sample_id'],selected=sel)
 return rows
def relationship(o,q,extra=()):
 err=evidence(q,o)
 if err:return err
 for key in ('var','period','role',*extra):
  if q.get(key)==None:return I
  if q[key]!=o[key]:return B
 if q.get('scale')==None:return I
 if q['scale']!=cat[o['var']]['unidad']:return B
def collective(o,q,d):
 err=relationship(o,q,('team','game','league','season','contract','cut','mode','regime'))
 if err:return err
 if 'alpha' in q and not number(q['alpha']):return B
 if q.get('model')!='CM-02' or not q.get('branches') or 'alpha' not in q:return I
 obj={k:v for k,v in o.items() if k in rf.objective()}
 obj.update(unit='TEAM_MATCH',available=q['available'],scale='equipo-encuentro')
 if set(obj)!=set(rf.objective()):return I
 if q['branches'].keys()-{'P','C','b'}:return B
 out=rf.direct(obj,q['branches'],alpha=q['alpha'],minimum=1)
 if isinstance(out,str):return out
 v=out['results'][1]
 d['reference']={k:out[k] for k in ('objective_id','config_id','materialization_id')}|dict(origin='RF',model='CM-02',output=v,scope={k:z for k,z in q.items() if k!='branches'},objective=obj)
 if v['unit']!=q['scale'] or v['scale']!='equipo-encuentro':return B
 return v['value'] if v['value']!=None else v['state']
def share(rows,d,o):
 pairs=[];bad={};key='id'
 for r in rows:
  i=r[key]
  scope=r.get('total_scope',{})
  stamps=[r['total_available']] if 'total_available' in r else []
  if isinstance(scope,dict) and 'available' in scope:stamps.append(scope['available'])
  statuses=[when(t,o['cut']) for t in stamps]
  if I in statuses and any(t and when(t,o['cut'])==I for t in stamps):
   bad[i]='FUTURE';continue
  if not stamps or any(statuses):
   bad[i]=B if B in statuses else I;continue
  if not isinstance(scope,dict) or context_error(scope,o|dict(game=i,regime=r['z'])):
   bad[i]=B;continue
  x,y=r['x'],r.get('total')
  if r.get('partition') is not True or y==None:bad[i]=I
  elif any(key in r.get('total_scope',{}) and r['total_scope'][key]!=r[key] for key in ('id','team','var','contract','period','role','z')):bad[i]=B
  elif type(y)!=int or x>y:bad[i]=B
  elif y==0:bad[i]=N
  else:pairs.append((i,frac(r['w']),x,y))
 d.update(valid_pairs=[x[0] for x in pairs],share_exclusions=bad)
 den=sum(w*y for _,w,x,y in pairs)
 d['share_sums']=[sum(w*x for _,w,x,y in pairs),den]
 if B in bad.values():return B
 if I in bad.values():return I
 return d['share_sums'][0]/den if den else I if 'FUTURE' in bad.values() else N
def projected(o,e,rate):
 err=evidence(e,o)
 if err:return err
 if isinstance(rate,str):return rate
 if any(e.get(k)==None for k in ('minutes','unit','conv','role','period','horizon')) or e.get('constant') is not True:return I
 if e['unit']!='min' or e['conv']!='nominal' or e['role']!=o['role'] or e['period']!=o['period']:return B
 if not number(e['minutes']) or not number(e['horizon']) or not 0<e['minutes']<=e['horizon']:return B
 return rate*frac(e['minutes'])/90
def scenarios(o,q,d,prop):
 err=evidence(q,o)
 if err:return err
 if q.get('complete') is not True or q.get('exclusive') is not True:return I
 items=q.get('items')
 if not items or not number(q.get('horizon')) or not q['horizon']:return I
 if not all(isinstance(v,dict) for v in items):return B
 if not all(v.get('id') for v in items) or len(set(v['id'] for v in items))!=len(items):return B
 if any(v.get('p')==None for v in items):return I
 if not all(number(v['p']) for v in items):return B
 w=[frac(v['p']) for v in items]
 if sum(w)!=1:return B
 means=[];minutes=F();pa=F();profile={}
 d['scenario_profile']=profile
 for v,p in zip(items,w):
  z=v.get('z');t=v.get('t');name=v['id']
  if not p:profile[name]='INACTIVE';means.append(None);continue
  err=evidence(v,o)
  if err:return err
  if z=='Q' or z is None:return I
  if z not in ('S','B','U','N'):return B
  if t is None or not v.get('role'):return I
  if v.get('unit')!='min' or v.get('conv')!='nominal' or not number(t) or t>q['horizon']:return B
  if z in ('S','B'):
   if not t:return B
   pa+=p
   if prop:
    basis=v.get('basis',q.get('basis'))
    err=evidence(basis,o)
    if err:return err
    if not basis.get('var') or not basis.get('contract'):return I
    if o['var']=='GK-06' and basis.get('eligible') is not True:return I
    components=('GK-01','GK-03') if o['var']=='GK-06' else ('DIS-02','DIS-01')
    pair=basis.get('numerator'),basis.get('denominator')
    if None in pair:return I
    if pair!=components:return B
    if v.get('mean')==None:return I
    if not number(v['mean']) or v['mean']>1:return B
    value=frac(v['mean'])
   else:
    if v.get('constant') is not True or v.get('rate')==None:return I
    if not number(v['rate']):return B
    value=frac(v['rate'])*frac(t)/90
  else:
   if t:return B
   if not prop and q.get('structural') is not True:return I
   value=N if prop else F(0)
  minutes+=p*frac(t);means.append(value);profile[name]=dict(z=z,value=value,p=p,t=t,role=v['role'])
 d['means']=means
 if prop:
  avg=sum(p*v for p,v in zip(w,means) if p and v!=N)/pa if pa and q.get('mean_authorized') is True else N if not pa else I
  return [N,pa,avg,minutes,N]
 result=rf.weighted(means,w)
 if isinstance(result,str):return result
 mu,spread=result
 return [mu,pa,mu/pa if pa else N,minutes,spread]
def composition(o,q):
 err=relationship(o,q)
 if err:return err
 if q.get('estimand')!='appearance':return B
def blend(o,q):
 if not isinstance(q,dict):return I
 if 'available' in q and when(q['available'],o['cut']):return when(q['available'],o['cut'])
 if context_error(q,o):return B
 w=q.get('weights');parts=q.get('parts')
 if not w or not parts:return I
 if len(w)!=len(parts) or not all(number(a) for a in w):return B
 v=[]
 for item,a in zip(parts,w):
  if not a:v.append(None);continue
  err=composition(o,item)
  if err:return err
  y=item.get('value')
  if y==None:return I
  if not number(y):return B
  v.append(frac(y))
 return rf.weighted(v,list(map(frac,w)),q.get('graph'))
def residual(o,q):
 err=relationship(o,q,('team','game'))
 if err:return err
 if q.get('scenario')!=o['regime']:return B
 if q.get('disjoint') is not True or not q.get('players') or q.get('total')==None:return I
 parts=q['players'];ids=[r.get('player') for r in parts]
 if not all(ids) or len(set(ids))!=len(ids) or not number(q['total']):return B
 for r in parts:
  if context_error({k:v for k,v in r.items() if k!='player'},o):return B
  if r.get('team')!=o['team'] or not number(r.get('value')):return B
  if any(k in r and r[k]!=q[k] for k in ('var','period','scale','scenario','game')):return B
  if 'available' in r and when(r['available'],o['cut']):return when(r['available'],o['cut'])
 delta=frac(q['total'])-sum(frac(r['value']) for r in parts)
 return B if delta<0 else delta
def safe(fn,*args):
 try:return fn(*args)
 except Reject as e:return str(e)
 except (KeyError,TypeError,ValueError,ArithmeticError,AttributeError,IndexError):return B
def modifier(o,ctx,history,d):
 factor=ctx.get('factor');prior=ctx.get('prior')
 if factor:
  err=composition(o,factor)
  if not err and (factor.get('origin')!=o['league'] or factor.get('destination')!=o['league']):err=B
  if not err and (not factor.get('effect') or not isinstance(factor.get('applied'),list)):err=I
  f=factor.get('value')
  d['adjusted']=err or (I if f==None else B if not number(f) else rf.adjust(history,factor['applied'],factor['effect'],frac(f),o['var']))
 if prior:
  a,k,y=[prior.get(x) for x in ('mass','k','value')]
  if k and evidence(prior,o):d['regularized']=evidence(prior,o);return
  if a==None or k==None:d['regularized']=I;return
  if not number(a) or not number(k):d['regularized']=B;return
  err=composition(o,prior) if k else None
  if k and (prior.get('authorized') is not True or y==None):err=err or I
  if k and y!=None and not number(y):err=B
  if a and isinstance(history,str):err=history
  if a and a!=d['mass']:err=B
  d['pure']=a==0 and k>0
  auth=dict(id=prior.get('id'),time=prior.get('available'))
  d['regularized']=err or rf.shrink(history,frac(y) if k else None,frac(a),frac(k),auth,o['cut'])
FIELDS={'history':1,'joint':1,'rate':2,'pooled':2,'simple':2,'projection':2,'share':3,'collective':3,'contribution':3,'adjusted':4,'regularized':4,'scenario':5,'appearance':5,'conditional':5,'minutes':5,'scenario_spread':5,'blend':5,'spread':5,'residual':3}
def compute(o,s,e,ctx,d):
 c=identity(o);k=o['var'];prop=c['naturaleza']=='proporción';count=c['naturaleza']=='conteo'
 v={name:N for name in FIELDS}
 if count:
  for key in FIELDS:
   if key!='joint':v[key]=I
 if s is None:
  rows=[]
  d['excluded']={}
  d['history_status']=I
 else:
  rows=select(o,s,c,d)
 weights=[frac(r['w']) for r in rows];mass=sum(weights);d.update(mass=mass,ess=ep.ess(weights) if mass else N)
 if not rows or not mass:
  v['history']=I if not rows else N
 else:
  history=m.weights([r['x'] for r in rows],weights,kind=c['naturaleza'])
  v['history']=history['mean'] if history['mean']!=None else history['estado']
 if prop:
  v['history']=v['joint']=I
  if k=='GK-06':d['limitation']='base de elegibilidad no acreditada'
  if k=='DIS-04' and rows:
   pairs=[]
   for r,w in zip(rows,weights):
    x,y=r.get('num'),r.get('den')
    if not r.get('components') or None in (x,y):break
    if r['components']!=['DIS-02','DIS-01'] or type(x)!=int or type(y)!=int or not 0<=x<=y or not y or float(F(x,y))!=r['x']:
     v['history']=v['joint']=B;break
    pairs.append((x,y,w))
   else:
    result=rf.proportions(k,pairs);d['proportions']=result
    v['history'],v['joint']=result['means'] if isinstance(result,dict) else [result]*2
 elif not count:
  model=ctx.get('model')
  if not isinstance(model,dict) or evidence(model,o):v['history']=evidence(model,o)
  elif not all(model.get(key) for key in ('id','source','scale','version')) or any(not r.get('model') for r in rows):v['history']=I
  elif any(evidence(r['model'],o) for r in rows):v['history']=next(evidence(r['model'],o) for r in rows if evidence(r['model'],o))
  elif model['scale']!=c['unidad'] or any(r['model']!=model for r in rows):v['history']=B
  return v
 else:
  records=[]
  for r,w in zip(rows,weights):
   t=r.get('t')
   if r.get('precision')!='exact':t=None
   records.append(ep.row(r['id'],r['z'],r['x'],t,w,precision=r.get('precision'),unit=r.get('time_unit'),conv=r.get('conv'),period=r['period'],available=r['available'],revision=r['revision'],source=r['source']))
  result=ep.estimate(records,d['ids'],var=k,convention='nominal')
  d['exposure']=result
  if rows:v['simple'],v['pooled'],v['rate']=result['es'][3:]
  d['sample_pair_coverage']=dict(numerator=len(result['pairs']),denominator=len(s['frame']) if s is not None else None)
  v['projection']=safe(projected,o,e,v['rate'])
  v['share']=safe(share,rows,d,o) if rows else I
  v['collective']=safe(collective,o,ctx.get('reference'),d)
  x,y=v['share'],v['collective']
  v['contribution']=B if B in (x,y) else x if isinstance(x,str) else y if isinstance(y,str) else x*y
  safe(modifier,o,ctx,v['history'],d)
  for key in ('regularized','adjusted'):v[key]=d.get(key,I)
  mix=safe(blend,o,ctx.get('blend'))
  v['blend'],v['spread']=mix if isinstance(mix,list) else [mix]*2
  v['residual']=safe(residual,o,ctx.get('parts'))
 sc=safe(scenarios,o,ctx.get('scenarios'),d,prop)
 for key,x in zip(('scenario','appearance','conditional','minutes','scenario_spread'),sc if isinstance(sc,list) else [sc]*5):v[key]=x
 return v
LABELS={'history':'media condicionada a aparición y rol','joint':'proporción conjunta','rate':'ES-06 ponderada','pooled':'ES-05 agrupada','simple':'ES-04 media de tasas','projection':'volumen condicionado a minutos','share':'cuota de producción por régimen','contribution':'volumen condicionado al régimen colectivo','collective':'referencia de equipo','residual':'residual sin asignar','adjusted':'media de aparición ajustada','regularized':'media de aparición regularizada','blend':'media de aparición combinada','spread':'dispersión entre estimaciones','scenario':'media incondicional hipotética','appearance':'masa de aparición sintética','minutes':'minutos hipotéticos','conditional':'media de escenarios con aparición','scenario_spread':'dispersión entre medias de escenarios'}
def estimate_individual(objective,sample,exposure,context,policy=None):
 data=canon(dict(objective=objective,sample=sample,exposure=exposure,context=context,policy=policy))
 o=objective;d=dict(excluded={},ids=[],mass=0,ess=N)
 v=safe(compute,o,data['sample'],exposure,context,d)
 if isinstance(v,str):v=dict.fromkeys(FIELDS,v)
 c=cat.get(o.get('var'),{});minimum=policy.get('minimum') if isinstance(policy,dict) else None
 results={}
 for field,j in FIELDS.items():
  x=v[field];unit=c.get('unidad','desconocida')
  if field in ('share','appearance'):unit='fracción'
  if field=='minutes':unit='min'
  if field in ('rate','pooled','simple'):unit='eventos/90 min'
  if field in ('spread','scenario_spread'):unit='eventos²'
  if field in ('spread','scenario_spread') and c.get('naturaleza')=='proporción':unit='fracción²'
  if x not in (I,B,N) and (not number(x) or unit=='fracción' and x>1):x=B
  n=len(d['ids'])
  if field in ('rate','pooled','simple','projection'):n=len(d.get('exposure',{}).get('pairs',[]))
  if field in ('share','contribution'):n=len(d.get('valid_pairs',[]))
  if field=='collective':n=d.get('reference',{}).get('output',{}).get('n',0)
  reason=rf.emit(x,o,n,minimum)
  if number(x) and ((field=='regularized' and d.get('pure')) or (field in ('rate','pooled','simple','projection') and B in d.get('exposure',{}).get('diagnostic',{}).values())):reason=['ABSTAIN','referencia pura o conflicto de exposición']
  if number(x) and field in ('contribution','collective') and d.get('reference',{}).get('output',{}).get('decision',['ABSTAIN'])[0]!='EMIT':reason=['ABSTAIN','referencia no emitible']
  results[field]=dict(estimand=LABELS[field],model_id=f'MI-{j:02}',version=L0,estimand_id=field,state=rf.state(x),value=str(frac(x)) if number(x) else None,decision=reason[0],cause=reason[1],unit=unit,scale='jugador-encuentro' if field not in ('collective','residual') else 'equipo-encuentro',n=n)
 out=clean(dict(version=L0,objective=o,config_id=uid(data),results=results,diagnostic=d,dependencies=dict(context=context,exposure=exposure,policy=policy),limits=['sintético','sin calibración ni independencia inferida']))
 out['materialization_id']=uid(out)
 return out
class Facade:
 def __init__(self):self.memo={}
 def estimate(self,objective,sample,exposure,context,policy=None):
  args=dict(objective=objective,sample=sample,exposure=exposure,context=context,policy=policy)
  key=uid(canon(args))
  if key not in self.memo:self.memo[key]=estimate_individual(**args)
  return deepcopy(self.memo[key])

from transporte import *
from math import isfinite
def valid(x):return type(x) in (int,float,F) and x>=0 and (type(x)!=float or isfinite(x))
def state(v):return v if type(v)==str else I if v==None else 'ZERO' if v==0 else 'OBSERVED'
def classify(k,j):
 c=cat[k];kind=c['naturaleza']
 why=['histórico propio','mapa de concesión compatible','espejo y referencia positiva','diseño identificable y enlace válido','masas compatibles y referencia autorizada','grafo acíclico y escala común'][j-1]
 status='APPLICABLE' if j==1 else 'CONDITIONAL'
 if 'equipo-encuentro' not in c['observacion']:status=N;why='exclusivamente jugador'
 elif kind=='proporción':
  if j==3:status=N;why='sin interacción multiplicativa'
  else:status='CONDITIONAL';why+='; base '+c['componentes']+('; enlace logit' if j==4 else '')
 elif kind=='modelo':status='CONDITIONAL';why+='; versión y escala del modelo fuente'
 return dict(variable=k,modelo=f'CM-{j:02}',estado=status,naturaleza=kind,unidad=c['unidad'],observacion=','.join(c['observacion']),motivo=c['nombre']+' / '+why,condiciones=c['agregacion'],prueba='PT-MC24',version=c['version'])
def overlap(p,c,field='events'):
 x,y=p[field],c[field];u=set(x)|set(y);both=set(x)&set(y)
 if any(x[i]!=y[i] for i in both):return B
 return dict(shared=sorted(both),union=sorted(u),J=F(len(both),len(u)) if u else N,independent=False)
def convex(p,c,a):
 if a==None:return I
 if not valid(a) or a>1:return B
 if a and p is not None and not valid(p) or a!=1 and c is not None and not valid(c):return B
 if a==1:return p if p!=None else I
 if not a:return c if c!=None else I
 if p==None or c==None:return I
 if not valid(p) or not valid(c):return B
 return a*p+(1-a)*c
def normalized(p,c,b,k='OFF-01',compatible=True):
 if classify(k,3)['estado']==N:return N
 if not compatible or any(x is not None and not valid(x) for x in (p,c,b)):return B
 if None in (p,c,b):return I
 if not all(map(valid,[p,c,b])):return B
 if not b:return N
 return F(p)*c/b
def adjust(v,tags,name,factor,variable=None):
 if variable is not None and cat[variable]['naturaleza']=='proporción':return N
 if not valid(v):return B
 if name in tags:return B
 if not valid(factor) or not factor:return B
 return v*factor
def emit(v,o,n,minimum):
 if not valid(v):return ['ABSTAIN',state(v)]
 if o['asof']!='AS_KNOWN':return ['ABSTAIN',o['asof']]
 if minimum==None:return ['ABSTAIN','sin política']
 if type(minimum)!=int or minimum<0:return ['ABSTAIN','política inválida']
 if n<minimum:return ['ABSTAIN','insuficiente']
 return ['EMIT','política sintética']
class Facade:
 def __init__(self):self.memo={}
 def evaluate(self,o,branches,**kw):
  key=uid(clean([o,branches,kw]))
  if key not in self.memo:self.memo[key]=direct(o,branches,via=True,**kw)
  return deepcopy(self.memo[key])
def strength(y,refs,w,target):
 if not len(y)==len(refs)==len(w) or not all(map(valid,w+y+[target])):return B
 for r in refs:
  if r['id'] in r['sources']:return B
  if m.utc(r['time'])>m.utc(r['cut']) or r['base']==None:return I
  if not valid(r['base']):return B
 den=sum(a*r['base'] for a,r in zip(w,refs))
 if not den:return N
 ratio=F(sum(a*x for a,x in zip(w,y)))/den
 return [ratio,ratio*target]
def accreditation_time(value,limit):
 if value is None or value=='':return I
 if not isinstance(value,str):return B
 try:instant=m.utc(value)
 except (ValueError,TypeError,OverflowError):return B
 return I if instant>limit else None

def transfer(x,f,o):
 if cat[o['var']]['naturaleza']=='proporción':return N
 proof=f.get('proof')
 if not isinstance(proof,dict):return I
 times=[accreditation_time(r.get('time'),m.utc(o['cut'])) for r in (f,proof)]
 if B in times:return B
 if I in times or not f.get('origin') or not proof.get('id'):return I
 if any(not proof.get(key) for key in ['source','version','unit','scale','origin','convention']):return I
 if proof['scale']!=cat[o['var']]['unidad']:return B
 if proof['unit']!='encuentro' or proof['version']!='v1' or proof['convention']!=o['period']:return B
 if o['contract']!=cat[o['var']]['version'] or f['origin']!=proof['origin']:return B
 for key in ('var','period','target','contract'):
  if key in proof and proof[key]!=(o['contract'] if key=='contract' else f.get(key)):return B
 if f.get('factor') is None:return I
 if f['target']!=o['league'] or f['period']!=o['period'] or f['var']!=o['var'] or not f['origin']:return B
 return adjust(x,[],'transfer',f['factor'])
def delta(a,b,compatible=True):
 if not compatible:return B
 return [b-a,F(b-a)/a if a else N]
def weighted(values,w,graph=None):
 if graph:
  def cycle(k,path):return k in path or any(cycle(t,path+[k]) for t in graph.get(k,[]))
  if any(cycle(k,[]) for k in graph):return B
 if w is None:return I
 if not isinstance(w,(list,tuple)):return B
 if None in w:return I
 if len(w)!=len(values) or not all(map(valid,w)) or sum(w)!=1:return B
 if any(v==B or v not in (None,I,N) and not valid(v) for v,a in zip(values,w) if a):return B
 if any(not valid(v) for v,a in zip(values,w) if a):return I
 mean=sum(a*v for v,a in zip(values,w) if a)
 return [mean,sum(a*(v-mean)**2 for v,a in zip(values,w) if a)]
def scenario(v,w,proof=None,limit=cut):
 if not isinstance(proof,dict) or not proof.get('id') or not proof.get('time') or m.utc(proof['time'])>m.utc(limit):return I
 if proof.get('complete') is None:return I
 if proof.get('exclusive') is None:return I
 if proof['exclusive'] is not True or proof['complete'] is not True:return B
 if not proof or w==None:return I
 if len(set(v))!=len(w):return B
 return weighted(list(v.values()),w)
def shrink(x,b,mass,k,authorized=None,limit=cut):
 if None in (mass,k):return I
 if not valid(mass) or not valid(k):return B
 if not mass+k:return N
 if k and not mass and (not isinstance(authorized,dict) or not authorized.get('id') or not authorized.get('time') or m.utc(authorized['time'])>m.utc(limit)):return I
 return convex(x,b,F(mass)/(mass+k))
def proportions(k,rows):
 if k in ('DIS-07','GK-06'):return I
 if k!='DIS-04':return N
 good=[];bad=[]
 for x,d,w in rows:
  if None in (x,d,w):bad.append(I)
  elif not dom.dominio('conteo',x) or not dom.dominio('conteo',d) or not valid(w) or x>d:bad.append(B)
  elif not d:bad.append(N)
  else:good.append((x,d,w))
 mass=sum(w for x,d,w in good)
 if not mass:return B if B in bad else I if I in bad else N
 return dict(means=[sum(w*F(x,d) for x,d,w in good)/mass,F(sum(w*x for x,d,w in good))/sum(w*d for x,d,w in good)],excluded=bad,coverage=F(len(good),len(rows)),pairs=good)
def total(a,b,x,y,frame=None):
 if not frame or not frame.get('id') or not frame.get('time'):return I
 member=frame.get('game')==a['game'] and set(frame.get('teams',[]))=={a['team'],b['team']} and a['rival']==b['team'] and b['rival']==a['team']
 if not member:return B
 if a['home']==b['home'] or any(a[k]!=b[k] for k in ('season','league','asof','start','unit')):return B
 try:frame_time=m.utc(frame['time'])
 except (TypeError,ValueError):return B
 if frame_time>m.utc(a['cut']):return I
 if None in (x,y):return I
 if not valid(x) or not valid(y):return B
 if a['team']==b['team'] or any(a[k]!=b[k] for k in ('game','var','period','mode','contract','cut','scale')):return B
 if validate(a)!='VALID' or validate(b)!='VALID':return B
 c=cat[a['var']]
 if 'encuentro' not in c['observacion'] or c['naturaleza']!='conteo' or not c['agregacion'].startswith('suma'):return N
 return [x+y,None]
def subset(total,success,compatible=True):
 if None in (total,success):return [I,total,success,'ABSTAIN']
 if not valid(total) or not valid(success):return [B,total,success,'ABSTAIN']
 if not compatible or success>total:return [B,total,success,'ABSTAIN']
 return [state(total-success),total-success]
import ajuste
def clean(x):
 if type(x)==float and not isfinite(x):return {'nonfinite':str(x)}
 if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [clean(v) for v in x]
 return x
def gate(o,q):
 c=cat[o['var']]
 if c['naturaleza']=='conteo':return None
 if not q or not all(q.get(k) for k in ('id','time','source','version','scale')) or m.utc(q['time'])>m.utc(o['cut']):return I
 if q['version']!='v1' or q['scale']!=c['unidad']:return B
 if c['naturaleza']=='proporción':
  if not q.get('base') or q.get('eligible') is None:return I
  if q['eligible'] is not True or q['base']!={'DIS-04':'intentos','DIS-07':'tiempo','GK-06':'tiros'}[o['var']]:return B
def checked_output(contract,block,value,components=()):
 # Única puerta de dominio y acreditación para candidatos y auxiliares.
 if value in (B,N):return value
 if block:return block
 if value is None or value==I:return I
 proportion=contract['naturaleza']=='proporción'
 for x in (value,*components):
  if not valid(x) or (proportion and x>1):return B
 return value

def direct(o,branches,alpha=F(1,2),minimum=None,tags=(),via=False,cfg=None):
 status=validate(o)
 if status!='VALID':return status
 cfg=cfg or {};q=cfg.get('proof');k=o['var'];contract=cat[k]
 branches=deepcopy(branches)
 for item in branches.values():item['rows'].sort(key=lambda x:dump(clean(x)))
 sig={s:signal(o,side=s,via=via,**branches[s]) if s in branches else I for s in ('P','C','b')}
 conf=clean(dict(objective=o,alpha=alpha,minimum=minimum,tags=tags,settings=cfg,branches=branches,version='1.0.0'))
 overlaps={}
 for l,r in [('P','C'),('P','b'),('C','b')]:
  if isinstance(sig[l],dict) and isinstance(sig[r],dict):overlaps[l+r]=[overlap(sig[l],sig[r],f) for f in ('events','valid_events')]
 data={s:v['value'] if type(v)==dict else v for s,v in sig.items()}
 p,c,b=[data[s] for s in ('P','C','b')]
 counts={s:v['n'] if type(v)==dict else 0 for s,v in sig.items()}
 results=[];block=gate(o,q);detail={}
 def resolve(active,calc):
  vals=[data[s] for s in active]
  if B in vals:return B
  if I in vals:return I
  if N in vals:return N
  return calc()
 def register(j,v,active,n=None):
  mid=f'CM-{j:02}'
  if classify(k,j)['estado']==N:v=N
  else:v=checked_output(contract,block,v)
  if n is None:n=min([counts[s] for s in active],default=0)
  dec=emit(v,o,n,minimum)
  if j==5 and cfg.get('mass')==0:dec=['ABSTAIN','referencia pura']
  results.append(dict(model_id=mid,version=o['contract'],state=state(v),value=v if valid(v) else None,dependencies=active,inactive={s:state(data[s]) for s in data if s not in active},decision=dec,cause=state(v) if not valid(v) else dec[1],n=n,unit=contract['unidad'],scale=o['scale'],estimand='media por equipo-encuentro',config_id=uid(conf)))
  data[mid]=v;counts[mid]=n
 if cfg.get('pairs') is not None:
  pairs=proportions(k,cfg['pairs']);detail['pairs']=pairs
  p=data['P']=pairs['means'][1] if isinstance(pairs,dict) else pairs
 register(1,p,['P'])
 active=['P'] if alpha==1 else ['C'] if alpha==0 else ['P','C']
 v=I if alpha is None else B if not valid(alpha) or alpha>1 or len(active)==2 and B in overlaps.get('PC',[]) else resolve(active,lambda:convex(p,c,alpha))
 register(2,v,active)
 active=['P','C','b']
 register(3,B if any(B in x for x in overlaps.values()) else resolve(active,lambda:normalized(p,c,b,k)),active)
 q=q or {}
 method=cfg.get('method','external')
 if method=='fit':
  detail['method']='fit'
  coef=ajuste.integrated(o,cfg,detail)
  register(4,coef,['training','metadata','exposure'],len(cfg['training']['ids']) if valid(coef) else 0)
 elif method=='external':
  coef=ajuste.coefficient(k,cfg.get('eta'),q.get('source'),q.get('time'),cfg.get('e'),o['cut'],proof=q)
  detail['method']='parámetros externos'
  register(4,coef,['eta','exposure','source'],int(valid(coef)))
 else:register(4,B,['method'])
 mass,z=cfg.get('mass'),cfg.get('k')
 active=(['CM-01'] if mass else [])+(['b'] if z else [])
 if None in (mass,z):v=I
 elif not valid(mass) or not valid(z):v=B
 else:v=resolve(active,lambda:shrink(data['CM-01'],b,mass,z,cfg.get('authorization'),o['cut']))
 register(5,v,active)
 w=cfg.get('weights');ids=['CM-02','CM-03']
 if w is None:mix=I
 elif not isinstance(w,list) or len(w)!=2 or cfg.get('component_scale',o['scale'])!=o['scale']:mix=B
 else:mix=weighted([data[s] for s in ids],w,cfg.get('graph'))
 detail['dispersion']=mix[1] if isinstance(mix,list) else None
 register(6,mix[0] if isinstance(mix,list) else mix,[s for s,x in zip(ids,w if isinstance(w,list) else []) if x])
 aux=None
 if 'values' in cfg:aux=scenario(dict(enumerate(cfg['values'])),w,q,o['cut'])
 if 'tags' in cfg:aux=adjust(cfg['x'],cfg['tags'],'home',cfg['factor'],k)
 if 'transfer' in cfg:aux=transfer(cfg['x'],cfg['transfer'],o)
 if cfg.get('operation')=='subset':aux=subset(cfg['x'],cfg['y'])
 if cfg.get('operation')=='total':
  other=o|dict(team=o['rival'],rival=o['team'],home=not o['home'])|cfg.get('other',{})
  aux=total(o,other,cfg['x'],cfg['y'],cfg.get('frame'))
 out=dict(objective_id=uid(o),config_id=uid(conf),configuration=conf,signals=sig,overlap=overlaps,results=results,detail=detail,aux=aux)
 if aux is not None:
  val=aux
  if isinstance(aux,list):val=(aux[0] if aux[0] in (B,I) else aux[1]) if cfg.get('operation')=='subset' else aux[0]
  components=[x for x,wgt in zip(cfg['values'],w) if wgt] if 'values' in cfg and isinstance(aux,list) and contract['naturaleza']=='proporción' else ()
  val=checked_output(contract,block,val,components)
  if val in (B,I,N):out['aux']=val
  out['auxiliary']=dict(state=state(val),value=val if valid(val) else None,decision=emit(val,o,1,minimum),dependencies=['componentes','contexto'],inactive={})
 out['materialization_id']=uid(out)
 return out

from base4 import *
from datetime import datetime,timezone,timedelta
from fractions import Fraction as F
from functools import lru_cache
import math
from decimal import Decimal,localcontext
from copy import deepcopy
from itertools import groupby
from operator import itemgetter
def audit(event,args):
 if event.startswith('socket.'):raise RuntimeError('red prohibida')
sys.addaudithook(audit)
sys.path.insert(0,str(C))
cwd=Path.cwd()
try:
 os.chdir(C)
 import perfiles as prior,marco
finally:os.chdir(cwd)
units=dict(MATCH='encuentro',TEAM_MATCH='equipo-encuentro',PLAYER_MATCH='jugador-encuentro',REFEREE_MATCH='árbitro-encuentro')
Y,N,U,NA,BAD,INC,OK='MATCH','NO_MATCH','UNKNOWN','NOT_APPLICABLE','INVALID','INCOMPLETE','VALID'
def require(b,status=BAD):
 if not b:raise ValueError(status)
def canon(v):
 return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False,default=lambda v:str(v) if type(v)==F else sorted(v)).encode()
def hid(v):return sha(canon(v))
@lru_cache(50000)
def utc(s):
 d=datetime.fromisoformat(s)
 require(d.tzinfo is not None)
 return d.astimezone(timezone.utc).isoformat()
def ratio(n,d,label):
 state=INC if d is None or n is None else BAD if min(n,d)<0 or n>d else NA if not d else OK
 return dict(num=n,den=d,estado=state,valor=F(n,d) if state==OK else None,marco=label)
def num(v):
 require(v is not None,INC)
 require(type(v) in (int,float,F) and (type(v)!=float or math.isfinite(v)) and v>=0)
 return F(str(v))
def decay(ages,h,unit):
 require(unit in (REAL,ELIG,'DAY'))
 h=num(h);require(h>0)
 exp=[num(x)/h for x in ages]
 if all(i.denominator==1 and i<=4096 for i in exp):return [F(1,2**int(i)) for i in exp]
 with localcontext() as ctx:
  ctx.prec=50
  require(max(exp,default=0)<10000,'INCOMPLETE: rango numérico')
  return [F(Decimal(2)**(-Decimal(i.numerator)/Decimal(i.denominator))) for i in exp]
def norm(w):
 w=list(map(num,w));z=sum(w);require(z>0,NA)
 return [i/z for i in w]
def compose(parts,alpha=None):
 require(parts and len(set(map(len,parts)))==1)
 if alpha is None:return [math.prod(map(num,col)) for col in zip(*parts)]
 alpha=list(map(num,alpha));require(sum(alpha)==1 and len(parts)==len(alpha))
 return [sum(col) for col in zip(*[[a*p for p in norm(w)] for w,a in zip(parts,alpha) if a])]
REAL='APPEARANCE'
ELIG='ELIGIBLE_APPEARANCE'
AXES=(REAL,ELIG,'MATCH','CALENDAR')
EXTERNAL=('context','role','generic','product','mix')
def value_ok(kind,x):
 if kind=='SYN-SIGNED':return type(x) in (int,F) or type(x)==float and math.isfinite(x)
 return kind in {v['naturaleza'] for v in prior.contracts.values()} and marco.domain(kind,x)
def statistic(x,kind):
 require(value_ok(kind,x))
 return F(str(x))
def ordered(pos):
 if pos is None:return
 require(isinstance(pos,(list,tuple)) and all(v==None or type(v)==int for v in pos))
 known=[i for i in pos if i!=None]
 require(all(a<b for a,b in zip(known,known[1:])) and (not known or known[-1]-known[0]<1000000))
def seal(u):
 return hid([u['context'],u['frame'],list(u['data']),u['data'],u['reject'],u['tie']])
def validate(u,c):
 require(seal(u)==u['fingerprint'])
 require(context(c)==u['context'],'INCOMPATIBLE')
 require(c.get('version')=='1.0.1' and c.get('objective') and str(c.get('reason') or '').strip())
 require(c.get('axis') in AXES and c.get('zone')=='UTC' and c.get('profile') in ('CORE','CUSTOM','FULL'))
 require(c['axis_unit'] in {REAL:['posición','aparición'],ELIG:['posición','aparición elegible'],'MATCH':['posición','partido'],'CALENDAR':['DAY']}[c['axis']])
 require('f1' not in c and 'F1' not in c)
 if c.get('action')!=None:
  require(c.get('authorization') is True and c.get('parent_id') and c['action'] in (1,2,3,4))
 if c.get('n')!=None:require(type(c['n'])==int and c['n']>0)
 if c['window']=='ALL':require(c.get('start') and c['start']<c['cut'])
 if c['window']=='SEASON':require(c.get('season') and c['start']<c['until'])
 if c['family']==5:require('jugador-encuentro' in prior.contracts[c['var']]['observacion'])
 if c['window']=='EXPECTED':require(c['axis']=='MATCH')
 if c.get('positions')!=None:
  ordered(c['positions'])
  require(c['axis']!=ELIG and len(c['positions'])==len(u['frame'] if c['axis']=='MATCH' and u['frame']!=None else u['data']))
 if c.get('appearance_positions')!=None:
  ordered(c['appearance_positions']);require(len(c['appearance_positions'])==len(u['data']))
 wt=c['weight']
 require(wt in ('uniform','minutes','DAY',REAL,ELIG,*EXTERNAL))
 if wt in (REAL,ELIG,'DAY'):
  require(num(c.get('h'))>0)
  require(c.get('weight_unit',wt)==wt)
  if wt=='DAY':require(c.get('anchor',c['cut'])<=c['cut'])
  else:require('anchor' not in c)
 if wt in (REAL,ELIG):require('jugador-encuentro' in prior.contracts[c['var']]['observacion'])
 if wt=='minutes':require(prior.contracts[c['var']]['naturaleza']=='conteo' and c['unit']=='PLAYER_MATCH')
 if wt in EXTERNAL:
  # También se verifica en una ampliación y antes de leer la caché.
  limit=c['extract'] if c['asof']=='RETROSPECTIVE' else c['cut']
  require(c.get('factor_time') and c['factor_time']<=limit,INC)
  require(c.get('factors') and (wt in ('product','mix') or len(c['factors'])==1))
  for column in c['factors']:
   require(type(column)==dict and set(column)<=set(u['data']))
   for t in column.values():
    val=num(t)
    if c.get('similarity'):require(val<=1)
  if wt=='mix':
   require(len(c['alpha'])==len(c['factors']) and sum(map(num,c['alpha']))==1)
 else:require(not c.get('factors'))
def coordinates(u,c):
 data=u['data'];frame=u['frame']
 # Se acredita antes de resolver la elegibilidad. El identificador no es un índice.
 real={i:r.get('appearance') for i,r in data.items()}
 supplied=c.get('appearance_positions')
 if c['axis']==REAL and 'positions' in c:
  if supplied!=None:require(supplied==c['positions'])
  supplied=c['positions']
 if supplied!=None:
  require(all(real[i] in (None,v) for i,v in zip(data,supplied)))
  real=dict(zip(data,supplied))
 ordered(list(real.values()))
 match={} if frame==None else dict(zip(frame,range(len(frame))))
 calendar={i:datetime.fromisoformat(r['end']).date().toordinal() for i,r in data.items()}
 if c['axis'] in ('MATCH','CALENDAR') and c.get('positions')!=None:
  dest=match if c['axis']=='MATCH' else calendar
  require(dest and len({v-p for v,p in zip(dest.values(),c['positions']) if p!=None})<=1)
  dest.update(zip(dest,c['positions']))
 return {REAL:real,'MATCH':match,'CALENDAR':calendar}
def temporal(u,c,maps,sets,window,numeric):
 kind=c['axis'];positions=maps[ELIG] if kind==REAL else maps[kind];data=u['data']
 if u['tie'] or ('positions' in c and c['positions']==None):return dict(estado=INC)
 frame=window if c['window']=='EXPECTED' else sets['S']
 if any(positions.get(i) is None for i in frame):return dict(estado=INC)
 if not frame:return axis(kind,[],[],[])
 lo,hi=positions[frame[0]],positions[frame[-1]]
 if hi-lo>=1000000:return dict(estado=INC)
 observed={};states=[];vals=[]
 if kind in (REAL,ELIG) and 'jugador-encuentro' not in prior.contracts[c['var']]['observacion']:return dict(estado=NA)
 for i,p in positions.items():
  if p==None:
   if i in data:return dict(estado=INC)
   continue
  if lo<=p<=hi:
   if p in observed:return dict(estado=INC)
   observed[p]=i
 for p in range(lo,hi+1):
  i=observed.get(p);v=None
  if i not in data:label='GAP'
  elif i in sets['X']:label='EXCLUDED'
  elif i in sets['Q']:label=U
  elif i not in sets['S']:label='EXCLUDED'
  elif i not in sets['VS']:
   state=data[i]['state'];label=state if state in ('ABSENT','NULL',NA) else BAD
  elif not numeric:label='PRESENT'
  else:
   v=data[i]['value'];label='HIT' if v>c['line'] else 'MISS'
  states.append(label);vals.append(v)
 if not numeric:
  return dict(estado=NA,posiciones=list(range(lo,hi+1)),estados=states,seleccion={i:positions[i] for i in sets['S']},rachas=None,medias=[None]*len(states),validos=states.count('PRESENT'),cobertura=[F(states[:j].count('PRESENT'),j) for j in range(1,len(states)+1)],motivo='orden estructural sin umbral numérico')
 out=axis(kind,list(range(lo,hi+1)),states,vals)
 out['originales']=[positions[i] for i in frame]
 out['seleccion']={i:positions[i] for i in sets['S']}
 out['discontinuidad']=any(x not in ('HIT','MISS') for x in states)
 if out['discontinuidad']:out['acf']=INC
 return out
def recency(u,c,maps,S,VS):
 wt=c['weight']
 if wt=='DAY':
  anchor=c.get('anchor',c['cut'])
  def days(k):
   delta=datetime.fromisoformat(anchor)-datetime.fromisoformat(u['data'][k]['end'])
   value=F(delta//timedelta(microseconds=1),86400000000)
   return int(value) if value.denominator==1 else value
  ages=[days(i) for i in VS]
 else:
  rank=maps[wt]
  anchor=rank.get(S[-1]) if S else None
  ages=[anchor-rank[i] if anchor!=None and rank.get(i)!=None else None for i in VS]
  if u['tie'] or any(rank.get(i)==None for i in S):ages=[None]*len(VS)
 c['recencia']=dict(eje=wt,unidad=wt,h=c['h'],ancla=anchor,ultima=S[-1] if S else None,distancias=ages)
 return ages
def weights(x,w,line=None,kind='conteo'):
 require(len(x)==len(w))
 base=dict(n=len(x),raw=w,mean=None,ess=None,uniforme=None,normalizados=[])
 try:
  values=[statistic(v,kind) for v in x]
  p=norm(w)
  ess=1/sum(i*i for i in p)
  pos=sum(i>0 for i in p)
  require(1<=ess<=pos<=len(x))
  return base|dict(estado=OK,normalizados=p,ess=ess,positivos=pos,mean=sum(i*v for i,v in zip(p,values)),uniforme=sum(values)/len(x),frecuencia=sum((i for i,v in zip(p,x) if v>line),F()) if line!=None else None)
 except ValueError as err:return base|dict(estado=str(err),raw=[None if isinstance(t,float) and not math.isfinite(t) else t for t in w])
def rates(pairs):
 x=[statistic(v,'conteo') for v,m in pairs];t=[statistic(m,'duración') for v,m in pairs]
 if not t or not min(t):return dict(estado=NA,limite='HA10')
 r=[90*v/m for v,m in zip(x,t)]
 return dict(estado=OK,total=sum(x),minutos=sum(t),result=[sum(x)/len(x),r,sum(r)/len(x),90*sum(x)/sum(t),['eventos','eventos/90 min','eventos/90 min']])
def logic(op,values,policy=None):
 if NA in values:
  require(policy in ('neutral',U,'exclude'))
  if policy=='exclude':return N
  require(policy!='neutral' or op!='NOT')
  values=[(U if policy==U else Y if op=='AND' else N) if v==NA else v for v in values]
 require(values and all(v in (Y,N,U) for v in values))
 if op=='NOT':
  require(len(values)==1)
  return {Y:N,N:Y,U:U}[values[0]]
 require(op in ('AND','OR'))
 dom=N if op=='AND' else Y
 return dom if dom in values else U if U in values else values[0]
def predicate(tree,meta,trace,op='AND'):
 if not tree:return Y
 if tree[0] in ('AND','OR','NOT'):
  return logic(tree[0],[predicate(t,meta,trace,tree[0]) for t in tree[1:]])
 k,v,*policy=tree
 require(k in ('league','home','role','minutes','context','rival','season','starter'))
 x=meta.get(k)
 state=U if x==None else NA if x==NA else Y if x==v else N
 trace.append([k,x,state])
 if state==NA:
  require(policy)
  if policy[0]=='exclude':return N
  if policy[0]==U:return U
  require(policy[0]=='neutral' and op!='NOT')
  return Y if op=='AND' else N
 return state
def axis(kind,pos,seq,values=None,policy='break'):
 if kind is None or pos is None or None in pos:return dict(estado=INC)
 if kind not in AXES or len(pos)!=len(seq) or any(type(i)!=int for i in pos) or any(i>=j for i,j in zip(pos,pos[1:])):return dict(estado=BAD)
 require(policy=='break' and all(k in ('HIT','MISS',U,'GAP',NA,'EXCLUDED','ABSENT','NULL',BAD) for k in seq))
 values=values if values!=None else [None]*len(pos)
 raw=dict(zip(pos,zip(seq,values)))
 hits=possible=best=upper=count=0;total=F();means=[];coverage=[];gaps=[]
 for t in range(pos[0],pos[-1]+1) if pos else []:
  state,v=raw.get(t,('GAP',None))
  if state in (U,'GAP','EXCLUDED','ABSENT','NULL',BAD,NA):gaps.append(t)
  hits=hits+1 if state=='HIT' else 0
  possible=possible+1 if state in ('HIT',U,'GAP','ABSENT','NULL',BAD) else 0
  best=max(best,hits);upper=max(upper,possible)
  if v!=None:
   # Temporal recibe solo valores admitidos por el contrato de origen.
   require(type(v) in (int,F) or type(v)==float and math.isfinite(v))
   count+=1;total+=F(str(v))
  means.append(total/count if count else None);coverage.append(F(count,len(means)))
 return dict(estado=OK,eje=kind,posiciones=pos,estados=seq,rachas=[best,upper],medias=means,cobertura=coverage,validos=count,huecos=gaps,acf=NA if len(set(b-a for a,b in zip(pos,pos[1:])))>1 or gaps else 'REQUIERE_VARIANZA')
def key(r):return tuple(r[k] for k in ('unit','entity','id','var','period','mode','contract'))
def universe(rows,frame,cfg):
 cfg=config(cfg)
 rows=deepcopy(rows);frame=deepcopy(frame)
 require(cfg['asof']!='RETROSPECTIVE' or cfg.get('extract'),INC)
 if frame!=None:require(cfg.get('frame_time'),INC)
 for row in rows:
  require(row.get('id') and row.get('entity') and row.get('f1') in (Y,N,U))
  require(row.get('end'),INC)
  require(all(isinstance(z,(tuple,list)) and len(z)==2 for z in row.get('meta',{}).values()))
  if isinstance(row.get('value'),float):require(math.isfinite(row['value']))
  if isinstance(row.get('value'),dict):
   require(all(not isinstance(v,float) or math.isfinite(v) for v in row['value'].values()))
 cutoff=utc(cfg['cut']);mode=cfg['asof'];require(mode in ('AS_KNOWN','RETROSPECTIVE','UNVERIFIED'))
 limit=utc(cfg['extract']) if mode=='RETROSPECTIVE' else cutoff
 require(limit>=cutoff)
 if frame is not None:
  require(len(frame)==len(set(frame)) and all(type(k)==str and k for k in frame))
  require(utc(cfg['frame_time'])<=limit)
 k=cfg['var'];require(k in prior.contracts)
 con=prior.contracts[k]
 require(cfg['contract']==con['version'] and units[cfg['unit']] in con['observacion'] and cfg['period'] in con['periodos'] and cfg['mode'] in ('original','ajustada'))
 pool={};reject={}
 for row in rows:
  i=row['id'];r=row.copy()
  require(key(r)==key(cfg|dict(id=i)) and (frame is None or i in frame))
  end=utc(r['end']);av=utc(r['avail']) if r['avail'] else None
  if not end<cutoff:reject[i]='fin';continue
  if (av is None and mode!='UNVERIFIED') or (av and av>limit):reject[i]='disponibilidad';continue
  require(type(r['order'])==int and r['rev'] and r['source'])
  r.update(end=end,avail=av,unverified=av is None)
  meta={};times={}
  for field,(v,d) in r.get('meta',{}).items():
   if d and utc(d)<=limit:meta[field]=v;times[field]=utc(d)
   elif not d and mode=='UNVERIFIED':meta[field]=v;times[field]=None;r['unverified']=True
  r['meta']=meta;r['known']=times
  pool.setdefault(i,[]).append(r)
 data={}
 for i,rr in pool.items():
  top=max(v['order'] for v in rr)
  candidates=[v for v in rr if v['order']==top]
  r=candidates[0].copy()
  sources=sorted(set(t['source'] for t in candidates))
  require(all((v|dict(source=None))==(r|dict(source=None)) for v in candidates))
  r['source']=sources
  st=r['state'];v=r['value']
  require(st in ('OBSERVED','ZERO','ABSENT','NULL',NA,BAD))
  r['valid']=st in ('OBSERVED','ZERO') and value_ok(con['naturaleza'],v) and (st=='ZERO')==(v==0)
  data[i]=r
 data=dict(sorted(data.items(),key=lambda t:(t[1]['end'],t[0])))
 if frame!=None:
  ends=[data[k]['end'] for k in frame if k in data]
  require(ends==sorted(ends))
 out=dict(data=data,frame=frame,reject={i:v for i,v in reject.items() if i not in data},context=context(cfg),tie=len({r['end'] for r in data.values()})!=len(data))
 out['fingerprint']=seal(out)
 return out
def context(c):
 c=config(c)
 return [c.get(k) for k in ('unit','entity','var','period','mode','contract','cut','asof','extract','frame_time')]
def coverage(sets,ns,ax):
 R,D,E,X,Q,V,I,S,VS=[sets[k] for k in 'R D E X Q V I S VS'.split()]
 require((R==None or set(D)<=set(R)) and set(D)==set(E+X+Q) and len(D)==len(E+X+Q) and set(E)==set(V+I) and len(E)==len(V+I) and set(S)<=set(E) and set(VS)==set(S)&set(V))
 def size(v):return len(v) if v!=None else None
 ratios=[ratio(size(a),size(b),label) for a,b,label in [(D,R,'D/R'),(E,D,'E/D'),(Q,D,'Q/D'),(V,E,'V/E'),(V,R,'V/R')]]
 ratios.extend(ratio(len(v),ns if ns!=None else 0,l) if ns!=None else dict(num=len(v),den=None,estado=NA,valor=None,marco=l) for v,l in [(S,'S/Ns'),(VS,'VS/Ns')])
 ratios.append(ratio(ax.get('validos'),len(ax['medias']) if 'medias' in ax else None,'eje esperado'))
 return ratios
def cfg(**kw):
 return dict(unit='PLAYER_MATCH',entity='J',var='OFF-01',period='REG',mode='original',contract='1.0',cut='2026-12-31T00:00Z',asof='AS_KNOWN',frame_time='2025-12-01T00:00Z',objective='descripción sintética',family=1,window='ALL',start='2025-12-01T00:00Z',expr=[],weight='uniform',reason='referencia uniforme',axis='APPEARANCE',axis_unit='posición',zone='UTC',line=0,version='1.0.1',profile='CORE')|kw
def obs(i,v,end,**kw):
 return dict(unit='PLAYER_MATCH',entity='J',id=str(i),var='OFF-01',period='REG',mode='original',contract='1.0',value=v,state='ABSENT' if v==None else 'ZERO' if v==0 else 'OBSERVED',end=end,avail=end,order=1,rev='1',source='sintética',f1=Y,meta={})|kw
def config(c):
 c=c.copy()
 for k in ('cut','frame_time','start','anchor','extract','until','known','factor_time'):
  if c.get(k):c[k]=utc(c[k])
 return c
def sample(u,c):
 require(context(c)==u['context'] and c['objective'] and c['reason'] and c['zone']=='UTC')
 c=config(c);validate(u,c);maps=coordinates(u,c);data=u['data'];R=u['frame'];D=list(data)
 w=c['window'];n=c.get('n');fam=c['family']
 require(fam in range(1,9))
 if fam==2:require(w in ('LAST','FIXED','EXPECTED','CALENDAR'))
 if 3<=fam<=7:require('"'+['league','home','role','context','rival'][fam-3]+'"' in canon(c['expr']).decode())
 require((fam==8)==(c['mode']=='ajustada'))
 E=[];X=[];Q=[];V=[];I=[];trace={}
 for i,r in data.items():
  log=[];f1=r['f1'];opt=predicate(c['expr'],r['meta'],log)
  match=logic('AND',[f1,opt])
  if f1==U:match=U
  trace[i]=[f1,opt,match,log]
  if match==Y:
   E.append(i);(V if r['valid'] else I).append(i)
  else:(Q if match==U else X).append(i)
 if w in ('LAST','FIXED','EXPECTED'):
  require(type(n)==int and n>0)
  raw={'LAST':E,'FIXED':D,'EXPECTED':R}[w];require(raw!=None,INC)
  window=raw[-n:]
  eligible=set(E)
  S=[i for i in window if i in eligible]
 else:
  require(w in ('ALL','CALENDAR','SEASON','STRUCTURE'))
  if w=='CALENDAR':
   require(c['days']>0 and c['unit_time']=='DAY')
   start=(datetime.fromisoformat(c['cut'])-timedelta(days=c['days'])).isoformat()
  else:start=c['start']
  if w in ('SEASON','STRUCTURE'):require(c['known']<=c['cut'])
  stop=min(c['cut'],c['until']) if w=='SEASON' else c['cut']
  S=[i for i in E if start<=data[i]['end']<stop and (w!='SEASON' or data[i]['meta'].get('season')==c['season'])]
  window=S
 valid=set(V)
 VS=[i for i in S if i in valid]
 sets=dict(R=R,D=D,E=E,X=X,Q=Q,V=V,I=I,S=S,VS=VS)
 x=[data[i]['value'] for i in VS]
 numeric=prior.contracts[c['var']]['naturaleza'] not in ('categoría','instante')
 maps[ELIG]=dict(zip(E,range(len(E))))
 ax=temporal(u,c,maps,sets,window,numeric)
 wt=c['weight'];ages=None
 if wt=='uniform':raw=[1]*len(VS)
 elif wt in (REAL,ELIG,'DAY'):
  ages=recency(u,c,maps,S,VS)
  raw=decay(ages,c['h'],wt) if None not in ages else [None]*len(ages)
 elif wt=='minutes':
  raw=[data[i]['meta'].get('minutes') for i in VS]
  require(0 not in raw,'HA10')
 else:
  require(wt in ('role','context','generic','product','mix'))
  factors=[[v.get(i) for i in VS] for v in c['factors']]
  if c.get('similarity'):require(all(num(t)<=1 for line in factors for t in line))
  raw=compose(factors,c['alpha'] if wt=='mix' else None)
 weighted=weights(x,raw,c['line'],prior.contracts[c['var']]['naturaleza']) if numeric else dict(estado=NA,raw=raw,mean=None,ess=None)
 cfg_id=hid(c)
 selected={i:data[i] for i in S}
 out=dict(universe_id=u['fingerprint'],config_id=cfg_id,parent_id=c.get('parent_id'),config=c,sets=sets,window=window,selected=selected,trace=trace,reject=u['reject'],weights=weighted,ages=ages,coverage=coverage(sets,n,ax),axis=ax,limits=['HA10 y HA18 diferidos','ESS sin independencia','sin predicción']+(['orden no acreditado'] if u['tie'] else []))
 out['metadata_coverage']={k:ratio(sum(k in r['meta'] for r in data.values()),len(R) if R!=None else None,k) for k in ('minutes','context')}
 out['sample_id']=hid(out)
 return out
def integrate(s):
 c=s['config'];a=s['selected'];frame=s['window'];rows=[]
 for j,i in enumerate(frame):
  if i not in a:continue
  r=a[i];v=r['value'] if r['valid'] else None
  st=r['state'] if r['valid'] or r['state'] not in ('OBSERVED','ZERO') else BAD
  rows.append(marco.obs(j,v,c['var'],indice=s['axis'].get('seleccion',{}).get(i,j),encuentro=i,estado=st,unidad=units[c['unit']],periodo=c['period'],entidad=c['entity'],modalidad=c['mode'],minutos=r['meta'].get('minutes'),grupo=r['meta'].get('role'),revision=s['sample_id'],fuente='adaptador MET-01.4'))
 o=prior.options(len(rows));o['pesos']=s['weights'].get('normalizados',[])
 if rows:o['excluir']=[rows[-1]['encuentro']]
 p=prior.profile(rows,frame,k=c['var'],mode=c['profile'],custom=c.get('custom',()),params=o,sample=s['sample_id'])
 if p['estado']==OK:
  p['eje_muestreo']=s['axis']
  if s['axis']['estado']==INC or s['axis'].get('discontinuidad') or (s['axis']['estado']==NA and not s['axis'].get('posiciones')):
   for k,t in prior.results(p).items():
    if (k.startswith('ED-08') or k in ('ED-06.07','DG-07','DG-08')) and k in p['seleccion'] and t['estado'] not in (NA,'UNVERIFIED'):
     t.update(estado=INC,valor=INC)
     if k.startswith('DG'):t['estado_diagnostico']=INC
  if s['weights']['estado']==INC and 'ED-02.04' in p['seleccion']:
   p['procedimientos']['ED-02.04'].update(estado=INC,valor=INC)
 return p
def compare(a,b):
 require(context(a['config'])==context(b['config']),'INCOMPATIBLE')
 out={}
 for k in ('S','VS'):
  x,y=set(a['sets'][k]),set(b['sets'][k])
  out[k]=[sorted(x&y),sorted(x|y),sorted(x-y),F(len(x&y),len(x|y)) if x|y else NA]
 return out
def combine(a,b,alpha):
 comp=compare(a,b)
 for i in comp['S'][0]:require(a['selected'][i]==b['selected'][i],'INCOMPATIBLE')
 ids=comp['VS'][1]
 parts=[]
 for s in (a,b):
  p=dict(zip(s['sets']['VS'],s['weights']['normalizados']))
  parts.append([p.get(i,0) for i in ids])
 return [ids,compose(parts,alpha)]
def expand(u,s,action,why,*,authorized=False,**params):
 require(authorized is True and type(why)==str and why.strip() and type(action)==int and action in range(1,7))
 require(s['universe_id']==seal(u)==u['fingerprint'])
 require(sample(u,s['config'])['sample_id']==s['sample_id'])
 require(not params if action>=5 else True)
 if action>=5:return ['LIMITADA' if action==5 else 'ABSTENCION',why]
 require(set(params)<=({1:{'n','start','days'},2:{'expr'},3:set(),4:{'factors','factor_time','similarity'}}[action]))
 c=s['config']|params|dict(parent_id=s['sample_id'],reason=why,action=action,authorization=True)
 if action==1:require(params and all(v<s['config'][k] if k=='start' else v>s['config'][k] for k,v in params.items()))
 if action in (2,3,4):c.update(family=1,expr=params.get('expr',[]))
 if action==3:c.update(window='ALL',n=None)
 if action==4:
  require(params.get('factor_time'),INC)
  require(params.get('factors'))
  c.update(weight='generic')
 c.pop('recencia',None)
 return sample(u,c)

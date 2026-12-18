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
 require(unit in ('APPEARANCE','DAY'))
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
def weights(x,w,line=None):
 require(len(x)==len(w))
 base=dict(n=len(x),raw=w,mean=None,ess=None,uniforme=None,normalizados=[])
 try:
  p=norm(w)
  ess=1/sum(i*i for i in p)
  pos=sum(i>0 for i in p)
  require(1<=ess<=pos<=len(x))
  return base|dict(estado=OK,normalizados=p,ess=ess,positivos=pos,mean=sum(i*num(v) for i,v in zip(p,x)),uniforme=sum(map(num,x))/len(x),frecuencia=sum((i for i,v in zip(p,x) if v>line),F()) if line!=None else None)
 except ValueError as err:return base|dict(estado=str(err),raw=[None if isinstance(t,float) and not math.isfinite(t) else t for t in w])
def rates(pairs):
 x=[num(v) for v,m in pairs];t=[num(m) for v,m in pairs]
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
 if kind not in ('MATCH','APPEARANCE','CALENDAR') or len(pos)!=len(seq) or any(type(i)!=int for i in pos) or any(i>=j for i,j in zip(pos,pos[1:])):return dict(estado=BAD)
 require(policy=='break' and all(k in ('HIT','MISS',U,'GAP',NA) for k in seq))
 values=values if values!=None else [None]*len(pos)
 raw=dict(zip(pos,zip(seq,values)))
 hits=possible=best=upper=count=0;total=F();means=[];coverage=[];gaps=[]
 for t in range(pos[0],pos[-1]+1) if pos else []:
  state,v=raw.get(t,('GAP',None))
  if state in (U,'GAP'):gaps.append(t)
  hits=hits+1 if state=='HIT' else 0
  possible=possible+1 if state in ('HIT',U,'GAP') else 0
  best=max(best,hits);upper=max(upper,possible)
  if v!=None:count+=1;total+=num(v)
  means.append(total/count if count else None);coverage.append(F(count,len(means)))
 return dict(estado=OK,eje=kind,posiciones=pos,estados=seq,rachas=[best,upper],medias=means,cobertura=coverage,validos=count,huecos=gaps,acf=NA if len(set(b-a for a,b in zip(pos,pos[1:])))>1 or gaps else 'REQUIERE_VARIANZA')
def key(r):return tuple(r[k] for k in ('unit','entity','id','var','period','mode','contract'))
def universe(rows,frame,cfg):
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
  r['valid']=st in ('OBSERVED','ZERO') and marco.domain(con['naturaleza'],v) and (st=='ZERO')==(v==0)
  data[i]=r
 data=dict(sorted(data.items(),key=lambda t:(t[1]['end'],t[0])))
 return dict(data=data,frame=frame,reject={i:v for i,v in reject.items() if i not in data},context=context(cfg),tie=len({r['end'] for r in data.values()})!=len(data))
def context(c):return [c.get(k) for k in ('unit','entity','var','period','mode','contract','cut','asof','extract','frame_time')]
def coverage(sets,ns,ax):
 R,D,E,X,Q,V,I,S,VS=[sets[k] for k in 'R D E X Q V I S VS'.split()]
 require((R==None or set(D)<=set(R)) and set(D)==set(E+X+Q) and len(D)==len(E+X+Q) and set(E)==set(V+I) and len(E)==len(V+I) and set(S)<=set(E) and set(VS)==set(S)&set(V))
 def size(v):return len(v) if v!=None else None
 ratios=[ratio(size(a),size(b),label) for a,b,label in [(D,R,'D/R'),(E,D,'E/D'),(Q,D,'Q/D'),(V,E,'V/E'),(V,R,'V/R')]]
 ratios.extend(ratio(len(v),ns if ns!=None else 0,l) if ns!=None else dict(num=len(v),den=None,estado=NA,valor=None,marco=l) for v,l in [(S,'S/Ns'),(VS,'VS/Ns')])
 ratios.append(ratio(ax.get('validos'),len(ax['medias']) if 'medias' in ax else None,'eje esperado'))
 return ratios
def cfg(**kw):
 return dict(unit='PLAYER_MATCH',entity='J',var='OFF-01',period='REG',mode='original',contract='1.0',cut='2026-12-31T00:00Z',asof='AS_KNOWN',frame_time='2025-12-01T00:00Z',objective='descripción sintética',family=1,window='ALL',start='2025-12-01T00:00Z',expr=[],weight='uniform',reason='referencia uniforme',axis='APPEARANCE',axis_unit='posición',zone='UTC',line=0,version='1.0.0',profile='CORE')|kw
def obs(i,v,end,**kw):
 return dict(unit='PLAYER_MATCH',entity='J',id=str(i),var='OFF-01',period='REG',mode='original',contract='1.0',value=v,state='ABSENT' if v==None else 'ZERO' if v==0 else 'OBSERVED',end=end,avail=end,order=1,rev='1',source='sintética',f1=Y,meta={})|kw
def config(c):
 c=c.copy()
 for k in ('cut','frame_time','start','anchor','extract','until','known'):
  if c.get(k):c[k]=utc(c[k])
 return c
def sample(u,c):
 require(context(c)==u['context'] and c['objective'] and c['reason'] and c['zone']=='UTC')
 c=config(c);data=u['data'];R=u['frame'];D=list(data)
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
 vector=[data[i]['value'] if i in valid and numeric else None for i in window]
 pos=c.get('positions',list(range(len(window))) if c['axis']=='APPEARANCE' else None)
 ax=axis(c['axis'],None if u['tie'] else pos,[U if v==None else 'HIT' if v>c['line'] else 'MISS' for v in vector],vector)
 wt=c['weight'];ages=None
 if wt=='uniform':raw=[1]*len(VS)
 elif wt in ('APPEARANCE','DAY'):
  if wt=='APPEARANCE':
   rank={i:j for j,i in enumerate(E)}
   ages=[rank[S[-1]]-rank[i] for i in VS]
  else:ages=[F(int((datetime.fromisoformat(c.get('anchor',c['cut']))-datetime.fromisoformat(data[i]['end'])).total_seconds()*1000000),86400000000) for i in VS]
  raw=decay(ages,c['h'],wt)
 elif wt=='minutes':
  raw=[data[i]['meta'].get('minutes') for i in VS]
  require(0 not in raw,'HA10')
 else:
  require(wt in ('role','context','generic','product','mix'))
  factors=[[v.get(i) for i in VS] for v in c['factors']]
  if c.get('similarity'):require(all(num(t)<=1 for line in factors for t in line))
  raw=compose(factors,c['alpha'] if wt=='mix' else None)
 weighted=weights(x,raw,c['line']) if numeric else dict(estado=NA,raw=raw)
 cfg_id=hid(c)
 selected={i:data[i] for i in S}
 out=dict(config_id=cfg_id,parent_id=c.get('parent_id'),config=c,sets=sets,window=window,selected=selected,trace=trace,reject=u['reject'],weights=weighted,ages=ages,coverage=coverage(sets,n,ax),axis=ax,limits=['HA10 y HA18 diferidos','ESS sin independencia','sin predicción']+(['orden no acreditado'] if u['tie'] else []))
 out['metadata_coverage']={k:ratio(sum(k in r['meta'] for r in data.values()),len(R) if R!=None else None,k) for k in ('minutes','context')}
 out['sample_id']=hid(out)
 return out
def integrate(s):
 c=s['config'];a=s['selected'];frame=s['window'];rows=[]
 for j,i in enumerate(frame):
  if i not in a:continue
  r=a[i];v=r['value'] if r['valid'] else None
  st=r['state'] if r['valid'] or r['state'] not in ('OBSERVED','ZERO') else BAD
  rows.append(marco.obs(j,v,c['var'],encuentro=i,estado=st,unidad=units[c['unit']],periodo=c['period'],entidad=c['entity'],modalidad=c['mode'],minutos=r['meta'].get('minutes'),grupo=r['meta'].get('role'),revision=s['sample_id'],fuente='adaptador MET-01.4'))
 o=prior.options(len(rows));o['pesos']=s['weights'].get('normalizados',[])
 if rows:o['excluir']=[rows[-1]['encuentro']]
 p=prior.profile(rows,frame,k=c['var'],mode=c['profile'],custom=c.get('custom',()),params=o,sample=s['sample_id'])
 if p['estado']==OK:
  p['eje_muestreo']=s['axis']
  if s['axis']['estado']!=OK or c['axis']!='APPEARANCE':
   for k,t in prior.results(p).items():
    if (k.startswith('ED-08') or k in ('ED-06.07','DG-07','DG-08')) and k in p['seleccion']:
     t.update(estado=INC,valor=INC)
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
def expand(u,s,action,why,**params):
 require(why and action in range(1,7))
 if action>=5:return ['LIMITADA' if action==5 else 'ABSTENCION',why]
 require(set(params)<=({1:{'n','start','days'},2:{'expr'},3:set(),4:{'factors'}}[action]))
 c=s['config']|params|dict(parent_id=s['sample_id'],reason=why,action=action)
 if action==1:require(params and all(v<s['config'][k] if k=='start' else v>s['config'][k] for k,v in params.items()))
 if action in (2,3,4):c.update(family=1,expr=params.get('expr',[]))
 if action==3:c.update(window='ALL',n=None)
 if action==4:c.update(weight='generic')
 # La expansión hereda el mismo contexto, comparado por instante UTC.
 ctx=list(u['context'])
 for j in (6,8,9):
  if ctx[j] is not None:ctx[j]=utc(ctx[j])
 return sample(u|dict(context=ctx),c)

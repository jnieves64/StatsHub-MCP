import motor4 as m
from fractions import Fraction as F
from math import isfinite,isclose,sqrt
from collections import Counter
cat=m.prior.contracts
NA,B,I='NOT_APPLICABLE','INVALID','INCOMPLETE'
def num(x):return type(x) in (int,F,float) and (type(x)!=float or isfinite(x)) and x>=0
def div(x,y):return F(x)/F(y) if y else NA
def frame(games,rows,cut):
 if games is None:return dict(ip=[I]*6,bounds=I)
 u={g['id']:g for g in games if g['linked'] and m.utc(g['end'])<m.utc(cut)}
 o=dict(U=u,E=[],C=[],K=[],A=[],S=[],B=[],states={},issues=[],revisions={})
 for i,g in u.items():
  for k in 'EC':
   if g.get(k) is True:o[k].append(i)
  candidates=[r for r in rows if r['id']==i and r.get('avail') and m.utc(r['avail'])<=m.utc(cut)]
  newest=max((r['rev'] for r in candidates),default=None)
  live=[r for r in candidates if r['rev']==newest]
  o['revisions'][i]=live
  states={r['z'] for r in live}
  if len(states)>1 or states-set('SBUNQ'):o['issues'].append(i)
  z=next(iter(states)) if len(states)==1 and i not in o['issues'] else 'Q'
  o['states'][i]=z
  if z!='Q':o['K'].append(i)
  if z in 'SB':o[z].append(i);o['A'].append(i)
 s,b,v,n,q=[Counter(o['states'].values())[k] for k in 'SBUNQ']
 a=s+b;k=a+v+n
 return o|dict(ip=[div(s,k),div(a,k),div(s,a),div(b,b+v),div(v+n,k),div(k,len(u))],bounds=[div(a,len(u)),div(a+q,len(u))])
def intervals(parts,h,reentry=False,verified=False):
 if not num(h) or any(not num(a) or not num(b) or not a<=b<=h for a,b in parts):return B
 end=total=union=0
 for a,b in sorted(parts):
  if union and a>end and not reentry:return B
  union+=max(0,b-max(end,a));total+=b-a;end=max(end,b)
 return dict(values=[union,total,total-union],accepted=total==union or verified)
def clock(x,unit='min',conv='nominal',precision='unknown',period='REG',convert=False):
 if not num(x) or unit not in ('min','s'):return B
 if convert and unit=='s':x=F(x)/60;unit='min'
 return dict(value=x,unit=unit,conv=conv,precision=precision,period=period,source='reported',interval=[max(0,x-F(1,2)),x+F(1,2)] if precision=='nearest' else None)
def state(x):return 'NULL' if x is None else B if not num(x) else 'ZERO' if x==0 else 'OBSERVED'
def row(i,z,x,t,w=1,precision='exact',unit='min',**kw):
 return dict(id=str(i),z=z,x=x,t=t,w=w,precision=precision,unit=unit,xstate=state(x),tstate=state(t),conv='nominal',period='REG',source='synthetic',revision=1,available=None)|kw
def valid(r):return r['z'] in ('S','B') and type(r['x'])==int and r['x']>=0 and r['xstate']==state(r['x'])
def pair(r,unit='min',requires=True):
 t=r['t']
 if r['unit']!=unit or B in (r['xstate'],r['tstate']) or t!=None and not num(t):return B
 if r['xstate'] in ('NULL','ABSENT') or r['tstate'] in ('NULL','ABSENT'):return I
 if not valid(r) or state(t)!=r['tstate']:return B
 if t==0:
  if r['precision']!='exact':return I
  return B if requires and r['x'] else NA
 return state(r['x'])
def nested(f):
 if isinstance(f,dict):return f.get('kind')!='COMPOSITE' or not f.get('parts') or any(map(nested,f['parts']))
 return f not in ('RECENCY','FUNCTIONAL','CONTEXTUAL','SAMPLING')
def ess(w):return div(sum(w)**2,sum(v*v for v in w))
def estimate(rows,expected,q=90,unit='min',factor='SAMPLING',var='OFF-01',requires=True,convention=None):
 if var not in cat:return B
 if cat[var]['naturaleza']!='conteo':return NA
 if not num(q) or not q or unit not in ('min','s') or len({(r['conv'] if convention is None else convention,r['period']) for r in rows})>1:return B
 u={r['id']:r for r in rows}
 if len(u)!=len(rows) or expected!=None and (len(set(expected))!=len(expected) or not set(u)<=set(expected)):return B
 a={k:r for k,r in u.items() if r['z'] in ('S','B')}
 v={k:r['x'] for k,r in a.items() if valid(r)}
 absent={k for k,r in u.items() if r['z'] in ('U','N')}
 contradictions=sorted(k for k in absent if any(u[k][field] not in (0,None) for field in ('x','t')) or B in (u[k]['xstate'],u[k]['tstate']))
 structural=sorted(absent-set(contradictions))
 opportunity_coverage=div(len(v)+len(structural),len(expected)) if expected!=None else I
 def exposure_status(r):
  if convention is not None:
   if r['unit'] not in (unit,None) or r['conv'] not in (convention,None):return B
   if r['unit'] is None or r['conv'] is None:return I
  return pair(r,unit,requires)
 st={k:exposure_status(r) for k,r in a.items()}
 j=sorted(k for k,s in st.items() if s in ('ZERO','OBSERVED'))
 x=[v[k] for k in j];t=[a[k]['t'] for k in j];w=[a[k]['w'] for k in j]
 missed=[] if expected is None else sorted(set(expected)-u.keys())
 empty=B if contradictions or B in st.values() else I if len(u)>len(a)+len(structural) or I in st.values() or missed or expected is None else NA
 total=sum(v.values())
 rates=[F(q)*i/F(y) for i,y in zip(x,t)]
 pool=F(q)*sum(x)/sum(t) if j else empty
 weighted=empty;eff=[];sizes=[NA,NA,NA]
 if j:
  if nested(factor) or any(i!=None and not num(i) for i in w):weighted=B
  elif None in w:weighted=I
  else:
   eff=[F(i)*y for i,y in zip(w,t)]
   sizes=[ess(t),ess(w),ess(eff)]
   weighted=F(q)*sum(F(i)*y for i,y in zip(w,x))/sum(eff) if sum(eff) else NA
 es=[total if v else empty,div(total,len(v)) if v else empty,div(total,len(v)+len(structural)) if structural or v else empty,div(sum(rates),len(j)) if j else empty,pool,weighted]
 return dict(contradictions=contradictions,opportunity_coverage=opportunity_coverage,es=es,states=[state(y) if not isinstance(y,str) else y for y in es],pairs=j,diagnostic=st,missing=missed,rates=rates,coverage=div(len(j),len(expected)) if expected!=None else I,production_coverage=div(len(v),len(a)),minutes=sum(t),excluded_x=total-sum(x),excluded_m=sum(r['t'] for k,r in a.items() if k not in j and num(r['t']) and r['unit']==unit and (convention is None or r['conv']==convention) and r['tstate']=='OBSERVED'),structural=structural,ess=sizes,effective=eff,mass=sum(eff),weights=w,factor=factor,originals=u,expected=expected,valid=sorted(v),warning='Cobertura y ESS no acreditan suficiencia')

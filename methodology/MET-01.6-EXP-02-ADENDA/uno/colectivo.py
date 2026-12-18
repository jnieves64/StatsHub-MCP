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
 if a==1:return p if p!=None else I
 if not a:return c if c!=None else I
 if p==None or c==None:return I
 if not valid(p) or not valid(c):return B
 return a*p+(1-a)*c
def normalized(p,c,b,k='OFF-01',compatible=True):
 if classify(k,3)['estado']==N:return N
 if not compatible:return B
 if None in (p,c,b):return I
 if not all(map(valid,[p,c,b])):return B
 if not b:return N
 return F(p)*c/b
def adjust(v,tags,name,factor):
 if name in tags:return B
 if not valid(factor) or not factor:return B
 return v*factor
def emit(v,o,n,minimum):
 if not valid(v):return ['ABSTAIN',state(v)]
 if o['asof']!='AS_KNOWN':return ['ABSTAIN',o['asof']]
 if minimum==None:return ['ABSTAIN','sin política']
 if n<minimum:return ['ABSTAIN','insuficiente']
 return ['EMIT','política sintética']
def direct(o,branches,alpha=F(1,2),minimum=None,tags=(),via=False):
 status=validate(o)
 if status!='VALID':return status
 if set(branches)!={'P','C','b'}:return I
 sig={k:signal(o,side=k,via=via,**v) for k,v in branches.items()}
 if not isinstance(sig['P'],dict):return sig['P']
 conf=dict(objective=o,models=['CM-01','CM-02','CM-03'],version='1.0.0',alpha=alpha,policy=minimum,adjustments=tags,parameters_available=known,estimand='media por equipo-encuentro',unit=cat[o['var']]['unidad'],population='L sintética',missing='sin imputación',selection={k:{j:x for j,x in v.items() if j!='rows'} for k,v in branches.items()})
 overlaps={}
 for l,r in [('P','C'),('P','b'),('C','b')]:
  if isinstance(sig[l],dict) and isinstance(sig[r],dict):
   overlaps[l+r]=[overlap(sig[l],sig[r],f) for f in ('events','valid_events')]
 p,c,b=[sig[k]['value'] if isinstance(sig[k],dict) else None for k in ('P','C','b')]
 vals=[p,convex(p,c,alpha),normalized(p,c,b,o['var'])]
 if B in overlaps.get('PC',[]) and alpha not in (0,1):vals[1]=B
 if any(B in pair for pair in overlaps.values()):vals[2]=B
 if c is None and alpha!=1:vals[1]=sig['C']
 if c is None or b is None:vals[2]=B if B in (sig['C'],sig['b']) else I
 results=[]
 for j,v in enumerate(vals,1):
  active=['P'] if j==1 else [k for k,mass in [('P',alpha),('C',1-alpha if valid(alpha) else None)] if mass] if j==2 else ['P','C','b']
  n=min((sig[k]['n'] for k in active if isinstance(sig[k],dict)),default=0)
  results.append(dict(model_id=f'CM-{j:02}',version='1.0',state=state(v),value=v if valid(v) else None,dependencies=active,decision=emit(v,o,n,minimum)))
 out=dict(objective_id=uid(o),config_id=uid(conf),estimand_id=uid([o,conf['estimand']]),configuration=conf,signals=sig,overlap=overlaps,results=results,limits=['sintético','sin independencia acreditada','sin calibración'])
 out['materialization_id']=uid(out)
 return out
class Facade:
 def __init__(self):self.memo={}
 def evaluate(self,o,branches,**kw):
  key=uid([o,branches,kw])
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
def transfer(x,f,o):
 if cat[o['var']]['naturaleza']=='proporción':return N
 if f.get('factor')==None or not f.get('proof') or m.utc(f['time'])>m.utc(o['cut']):return I
 if f['target']!=o['league'] or f['period']!=o['period'] or f['var']!=o['var'] or not f['origin']:return B
 return adjust(x,[],'transfer',f['factor'])
def delta(a,b,compatible=True):
 if not compatible:return B
 return [b-a,F(b-a)/a if a else N]
def weighted(values,w,graph=None):
 if graph:
  def cycle(k,path):return k in path or any(cycle(t,path+[k]) for t in graph.get(k,[]))
  if any(cycle(k,[]) for k in graph):return B
 if w==None or None in w:return I
 if len(w)!=len(values) or not all(map(valid,w)) or sum(w)!=1:return B
 if any(v==B or v not in (None,I,N) and not valid(v) for v,a in zip(values,w) if a):return B
 if any(not valid(v) for v,a in zip(values,w) if a):return I
 mean=sum(a*v for v,a in zip(values,w) if a)
 return [mean,sum(a*(v-mean)**2 for v,a in zip(values,w) if a)]
def scenario(v,w,proof=True):
 if not proof or w==None:return I
 if len(set(v))!=len(w):return B
 return weighted(list(v.values()),w)
def shrink(x,b,mass,k,authorized=True):
 if None in (mass,k):return I
 if not valid(mass) or not valid(k):return B
 if not mass+k:return N
 if k and not authorized:return I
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
def total(a,b,x,y):
 if a['team']==b['team'] or any(a[k]!=b[k] for k in ('game','var','period','mode','contract','cut','scale')):return B
 c=cat[a['var']]
 if 'encuentro' not in c['observacion'] or c['naturaleza']!='conteo' or not c['agregacion'].startswith('suma'):return N
 return [x+y,None]
def subset(total,success,compatible=True):
 if not compatible or success>total:return [B,total,success,'ABSTAIN']
 return ['OBSERVED',total-success]

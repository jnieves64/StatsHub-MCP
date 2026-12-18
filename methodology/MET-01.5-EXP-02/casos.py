from adaptar import *
from contexto import *
from pre import save,Z,load
import sys
f=load(Z/'fixtures.json')
cut='2026-01-10T12:00Z'
def dated(r,i):
 day=f'2026-01-{i+1:02}T00:00Z' if i<9 else '2026-02-'+str(i).zfill(2)+'T00:00Z'
 return r|dict(end=day,available=day,frame_time='2025-12-01T00:00Z')
rows=[dated(row(i,*v),i) for i,v in enumerate(f['production'])]
ids=list('0123')
future=rows[0]|dict(revision=2,x=100,available='2026-01-11T00:00Z')
new=future|dict(x=5,available=cut)
def run(rs):return integrated(rs,ids,cut=cut)
def calc(rs):return estimate(rs,[r['id'] for r in rs])
ctx=['g','team','REG','nominal']
e=dict(context=ctx,out='A',time=30,entry=0,z='B',rev=1,id='a')|{'in':'B','return':False}
e2=e|dict(out='C',time=60,id='b')
def ev(rs,auth=False):
 a=events(rs,ctx,90,auth)
 return len(a) if isinstance(a,list) else a
ref=dict(entity='J',period='REG',mode='REAL',unit='jugador-encuentro',scope='segment',version='1.0',cut=cut)
def de(x=2,y=5,k='OFF-02',d=2,**v):
 c=ref|dict(available=cut,aggregate=True,proof=True,evidence='synthetic',denominator={1:'EXP-01',2:links.get(k),5:'magnitud original'}[d],dimension={1:'min',2:'opportunity',5:None}[d])
 return apply(k,d,x,y,ref,c|v)
def case(i):
 a=rows+[future]
 if i==1:
  g=run(a)['diagnostics'];return [g['es'][0],*g['es'][4:],g['originals']['0']['revision']]
 if i==2:return run(a)==run(a[::-1])==run(a[2:]+a[:2])
 if i==3:
  o=run(rows+[new,new]);g=o['diagnostics']
  return [g['es'][0],g['es'][4],len(g['pairs']),run(rows+[new,new|dict(x=7)]),o['sample']!=run(rows)['sample']]
 if i==4:
  r=rows[0]|dict(end='2026-01-01T04:00Z',available='2026-01-01T00:00-05:00')
  one=lambda t:integrated([r],['0'],cut=t)
  v=one('2026-01-01T04:30Z')
  dates=['2026-01-10T06:59-05:00','2026-01-10T07:00-05:00','2026-01-10T07:01-05:00']
  desc=dict(roles={'a':1},events=[],version=1,evidence='x',until='2026-12-31T00:00Z')|{'from':'2025-01-01T00:00Z'}
  meta=lambda k,t:run([rows[0]|{k:t}]+rows[1:])['diagnostics']
  return [v==I or '0' not in v['diagnostics']['pairs'],one('2026-01-01T05:00Z')==one('2026-01-01T00:00-05:00'),[role(desc|dict(available=t),cut,'g') for t in dates],['0' in meta('time_available',t)['pairs'] for t in dates],[meta('weight_available',t)['es'][5]==F(32,5) for t in dates],run([rows[0]|dict(end=None)]+rows[1:])]
 if i==5:
  g=calc([row('U','U',5,90),row('S','S',2,90)])
  return [g['es'][2],g.get('contradictions'),g.get('opportunity_coverage'),g['pairs']]
 if i==6:
  g=calc([row(j,*v) for j,v in enumerate([('N',1,0),('N',None,1),('U',None,0),('N',None,None)])])
  return [g['structural'],g.get('contradictions')]
 if i==7:
  g=calc([row(1,'Q',None,None),row(2,'S',None,2),row(3,'B',None,5,xstate='ABSENT'),row(4,'PENDING',None,None)])
  return [g['structural'],g['es'][2],g.get('opportunity_coverage')]
 if i in (8,12,20):
  from prueba import test
  r=test()[0];fe=r['FE']
  if i==8:return [fe[5],fe[6],fe[4]]
  if i==12:return [[ev([e|v]) for v in [dict(context=['g','team','ET','nominal']),{'in':'A'},dict(entry=31),dict(time=99)]],fe[9],stay(90,'MATCH_END')['censored']]
  return [fe[13],r['PT'][24][-1],r['EX'][5]]
 if i==9:return ev([e,e2])
 if i==10:return [ev([e,e]),ev([e,e|dict(rev=2,time=35)])]
 if i==11:
  mid=e|dict(out='B',entry=30,time=45,id='c')|{'in':'D'}
  back=e2|{'return':True}
  return [ev([back,e,mid],True),ev([e,back],True),ev([e,mid,back])]
 if i==13:return [de(3,2,**v) for v in [{},dict(success=False),dict(success=True)]]+[de()]
 if i==14:return [de(4,5,'DIS-02'),de(6,5,'DIS-02'),de(2,1,'OFF-01',1)]
 if i==15:return [de(**{k:'x'}) for k in ['entity','scope','period','mode','unit','dimension']]+[de(y=-1),de(aggregate=False),de(available='2026-01-11T00:00Z'),de(proof=False),de(denominator='DIS-01'),de(available='2026-01-10T09:00-05:00')]
 if i==16:return [de(.5,None,'DIS-04',5),de(.5,5,'DIS-04',1),de(y=None),de(0,0),de(2,0),de(evidence=None)]
 dist=lambda p:mix([('S',.1,90),('B',.2,30),('N',p,0),('S',0,110)])
 if i==17:
  a=dist(.7);v=list(a['cdf'].values())
  return [[quant(a,p) for p in [0,.7,.9,1]],v==sorted(v),isclose(v[-1],1,rel_tol=1e-12,abs_tol=1e-12)]
 if i==18:
  x,y=[mix([(z,fn(F(p)),t) for z,p,t in f['mix']]) for fn in [float,F]]
  return [x['values'],y['values'],x['mass'][0]]
 if i==19:
  a=dist(.6999999999995)
  return [a.get('residual')==F(-5,10**13),a['mass'][0]==F('0.6999999999995'),dist(.69999999999),dist(-1),dist(float('nan')),dist(float('inf')),quant(a,-1),quant(a,2),quant(a,1)]
def clean(x):
 if isinstance(x,F):return x.numerator if x.denominator==1 else str(x)
 if isinstance(x,list):return list(map(clean,x))
 return x
if __name__=='__main__':
 results=[]
 for i in range(1,21):
  try:results.append(clean(case(i)))
  except Exception as exc:results.append({'exception':type(exc).__name__})
 save(sys.argv[1]+'.json',results)
 print([i+1 for i,(a,b) in enumerate(zip(results,load(Z/'pc.json'))) if a!=b['expected']])

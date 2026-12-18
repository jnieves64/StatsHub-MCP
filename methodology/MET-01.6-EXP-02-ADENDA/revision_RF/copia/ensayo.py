from colectivo import *
import ajuste as fit
import math
from plan import proof,base
def scenario(v,w,proof_arg=proof):
 import colectivo
 return colectivo.scenario(v,w,proof_arg)
def total(a,b,x,y):
 import colectivo
 return colectivo.total(a,b,x,y,base['frame'])
def shrink(x,b,mass,k):
 import colectivo
 return colectivo.shrink(x,b,mass,k,proof)
def external(k,t,src,time):
 return fit.coefficient(k,t,src,time,proof=proof|dict(scale='eventos esperados',source=src,version=src.split('-')[-1] if src else None))

o=objective()
half=F(1,2)
def bundle(p=16,c=14,b=12):
 return {k:dict(rows=history([x],first=i,producer=prod),frame=['M'+str(i)],mirror=k=='C') for i,(k,x,prod) in enumerate([('P',p,'A'),('C',c,'D'),('b',b,'C')],1)}
def prepare(b):
 for r in b['C']['rows']:r['against']='B'
 return b
def forecasts():
 bs=prepare(bundle())
 v=direct(o,bs)
 return [r['value'] if r['value']!=None else r['state'] for r in v['results'][:3]],v
def series(x,w=None,**kw):
 return signal(o,history(x,w),['M'+str(i+1) for i in range(len(x))],**kw)
def solve(X,y,e,binom=False,edges=None):
 r=fit.fit(X,y,e,[1]*len(y),list(range(len(y))),binom,edges)
 evidence['fits'].append(dict(inputs=[X,y,e,binom,edges],result=r))
 return r
def run():
 global evidence
 evidence=dict(fits=[])
 fc=[];pt=[];rg=[]
 r=history([4])[0]|dict(available='2026-01-02T00:00Z')
 late=r|dict(revision=2,value=99,period='ET',available='2026-01-11T00:00Z',frame='incompatible')
 first=lambda rows:signal(o,rows,['M1'])
 a=first([late,r]);evidence['first']=a
 fc.append([int(a['observations']['M1']['rev']),a['value']] if type(a)==dict else a)
 b=series([8,12,20],[1,2,1]);w=b['weights']
 fc.append([b['value'],w['uniforme'],w['ess'],b['n'],w['positivos']])
 p=series([8,12]);cr=history([12],first=2)+history([14],first=3,producer='D')
 for item in cr:item['against']='B'
 def concession(rs,proof=True):return signal(o,rs,['M2','M3'],'C',proof)
 c=concession(cr);ov=overlap(p,c)
 evidence['mirror']=[p,c,ov,overlap(p,c,'valid_events')]
 fc.append([','.join(ov['shared']),len(ov['union']),ov['J'],p['value'],c['value'],ov['independent']])
 v,full=forecasts();evidence['full']=full
 fc.append(v+[F(full['signals'][k]['value'])/full['signals']['b']['value'] for k in 'PC'])
 zero=direct(o,prepare(bundle(b=0)))
 fc.append([r['value'] if r['value']!=None else r['state'] for r in zero['results'][:3]])
 orig=deepcopy(v)
 fc.append([adjust(v[1],['home'],'home',F(11,10)),orig==v])
 refs=[dict(id=i,sources=['L'],base=z,cut=f'2026-01-0{i}T18:00Z',time=known) for i,z in enumerate([4,12],1)]
 power=lambda rs:strength([8,12],rs,[1,1],10)
 fc.append(power(refs))
 tr=dict(factor=F(5,4),origin='L2',target='L',proof=proof,time=known,var='OFF-01',period='REG')
 fc.append([transfer(8,tr,o),8])
 se,sr=[series([4,6,8,10],window=n) for n in (None,2)]
 evidence['windows']=[se,sr]
 u,z=se['value'],sr['value']
 fc.append([u,z,*delta(u,z),overlap(se,sr)['J']])
 evidence['escenarios_adenda']=esc.mix([('S',F(3,4),75),('B',F(1,4),25)])
 assert evidence['escenarios_adenda']['values'][0]==F(125,2)
 for key in ['cdf','mass']:evidence['escenarios_adenda'][key]=list(evidence['escenarios_adenda'][key].items())
 fc.append(scenario({'s1':12,'s2':16},[F(3,4),F(1,4)]))
 fc.append(subset(2,3))
 pairs=[(2,2,1),(3,6,1)]
 fc.append(proportions('DIS-04',pairs)['means'])
 exposure_info=exposure();evidence['exposure']=exposure_info
 fc.append(exposure_info['fe7'])
 fc.append([shrink(16,12,3,1),16])
 intercept=[[1],[1]]
 log=solve(intercept,[2,4],[1,2])
 fc.append([math.exp(log['beta'][0]),log['beta'][0],log['means'],log['converged']])
 fc.append(weighted(v[1:],[F(3,4),F(1,4)]))
 other=objective(team='B',rival='A',home=False)
 fc.append(total(o,other,16,10))
 part=series([6,None]);evidence['partial']=part
 fc.append([part['value'],F(part['n'],len(part['sets']['R'])),*emit(part['value'],o,part['n'],2)])
 modes=['UNVERIFIED','RETROSPECTIVE','AS_KNOWN']
 evidence['modes']={mode:signal(objective(asof=mode),history([4,4]),['M1','M2']) for mode in modes}
 pt.append([validate(objective(rival='A')),validate(objective(cut=start)),*[emit(evidence['modes'][mode]['value'],objective(asof=mode),evidence['modes'][mode]['n'],2)[0] for mode in ['UNVERIFIED','RETROSPECTIVE','AS_KNOWN']]])
 pt.append([first([r,r])['n'],first([r,r|dict(value=5)]),first([r|dict(meta_time=late['available'])])])
 a0=series([8,12,20],[1,0,1])['weights']
 pt.append([[a0[k] for k in ('mean','ess','uniforme')],*[series([8,12,20],ws) for ws in [[0,0,0],[1,-1,1],[1,None,1],[1,float('nan'),1],[1,True,1]]]])
 pt.append([concession(cr,False),overlap(p,concession([cr[0]|dict(value=13),cr[1]])),overlap(dict(events={}),dict(events={}))['J']])
 pt.append([convex(16,None,1),convex(None,14,0),convex(16,14,1.1),convex(16,14,None)])
 pt.append([state(normalized(0,14,12)),normalized(16,14,None),normalized(16,14,-2),normalized(16,14,12,compatible=False)])
 pt.append([convex(adjust(16,[],'home',1),adjust(14,[],'home',1),half),adjust(16,['home'],'home',1)])
 X=get('fixtures.json')['design'];y=[6,2,12,4]
 edges=[(t,r) for t in ['T1','T2'] for r in ['R1','R2']]
 model=solve(X,y,[1]*4,edges=edges)
 pt.append([model[k] for k in ('rank','converged','beta','means')])
 pt.append([solve([a+[a[1]] for a in X],y,[1]*4),solve([X[0],X[3]],[6,4],[1,1],edges=[edges[0],edges[3]]),solve(intercept,[0,0],[1,1]),state(series([0,0])['value'])])
 binom=solve(intercept,[2,3],[2,6],True)
 pt.append([binom['means'][0],binom['beta'][0],solve(intercept,[2,6],[2,6],True),fit.link(0,True)])
 pt.append([[external(k,math.log(1.5),src,t) for src,t in [('synthetic-v1',known),(None,known),('v1',late['available'])]] for k in ['OFF-11','OFF-12']])
 pt.append([power([refs[0]|dict(sources=[1]),refs[1]]),power([refs[0]|dict(time=cut),refs[1]]),power([r|dict(base=0) for r in refs])])
 pt.append([transfer(8,tr|kw,o) for kw in [dict(factor=None),dict(factor=-1),dict(target='Z')]]+[transfer(8,tr,objective(var='DIS-04'))])
 pt.append([*delta(0,2),delta(7,9,False)])
 pt.append([scenario({'a':12,'b':None},[1,0])[0],scenario({'a':12,'b':16},[half,F(1,4)]),scenario({'a':12,'b':16},None),scenario({'a':12,'b':16},[half,half],False)])
 mix=proportions('DIS-04',pairs+[(0,0,1),(1,0,1),(4,3,1),(None,4,1)])
 pt.append([mix['excluded'],*mix['means'],mix['coverage']])
 pt.append([proportions('DIS-07',pairs),proportions('GK-06',pairs),normalized(1,1,1,'DIS-04'),validate(objective(unit='PLAYER_MATCH'))])
 epc=exposure_info
 expgoal=json.loads((dirs[3]/'objetivos.json').read_bytes())
 pt.append([*[list(map(F,x['es']))==list(map(F,expgoal['missing_unit']['es'])) and x['pairs']==['1','2'] and x['diagnostic']['0']==I for x in epc['missing']],epc['future']])
 pt.append([shrink(16,12,a,b) for a,b in [(3,0),(0,1),(0,0),(3,-1),(6,2)]])
 pt.append([weighted([15,None],[1,0])[0],weighted([15,None],[half,half]),weighted([15,16],[half,F(1,4)]),weighted([15,16],[-1,2]),weighted([15,16],[half,half],{'05':['06'],'06':['05']})])
 pt.append([total(o,o,16,10),*[total(o|dict(var=k),other|dict(var=k),16,10) for k in ('DIS-04','OFF-11')],total(o,other|dict(period='H1'),16,10),*total(o,other,16,10)])
 pt.append([*subset(3,2),subset(3,2,False)[0],subset(2,3)[-1]])
 cache=Facade();bs=prepare(bundle());same=cache.evaluate(o,bs)
 def changed(x):return x['materialization_id']!=full['materialization_id']
 alt=deepcopy(bs);alt['P']['rows'][0]['revision']=2
 mod=cache.evaluate(o,bs);mod['results'].clear()
 order=deepcopy(bs);order['P']=dict(rows=history([16,18]),frame=['M1','M2'])
 perm=deepcopy(order);perm['P']['rows'].reverse()
 pt.append([full==same,cache.evaluate(o,dict(reversed(list(bs.items()))))==full and cache.evaluate(o,order)==cache.evaluate(o,perm),changed(cache.evaluate(o,bs,alpha=1)),changed(cache.evaluate(o,prepare(bundle(b=13)))),changed(cache.evaluate(o,alt)),changed(cache.evaluate(objective(cut='2026-01-10T13:00Z'),bs)),cache.evaluate(o,bs)==full])
 matrix=[classify(k,j) for k in cat for j in range(1,7)]
 samplevars='OFF-01 OFF-02 OFF-08 TER-01 TER-02 DCP-01 DIS-04 DIS-07 GK-06 OFF-11 OFF-12 EXP-01 EXP-02'.split()
 tests={}
 for k in samplevars:
  kind=cat[k]['naturaleza']
  tests[k]=[validate(objective(var=k)),validate(objective(var=k,unit='PLAYER_MATCH'))]
  if kind=='conteo':tests[k]+=[signal(objective(var=k),history([2],variable=k),['M1'])['value'],normalized(2,1,0,k)]
  if kind=='proporción':tests[k]+=[proportions(k,pairs),normalized(1,1,1,k)]
  if kind=='modelo':tests[k]+=[external(k,0,'v1',known),external(k,0,None,known)]
 evidence['branches']=tests
 ok=all(r[1]==B and r[0]==(B if k.startswith('EXP') else 'VALID') for k,r in tests.items()) and all(tests[k][2:]==[2,N] for k in samplevars[:6]) and all(tests[k][2]==I for k in ['DIS-07','GK-06']) and all(tests[k][2:]==[1,I] for k in ['OFF-11','OFF-12']) and tests['DIS-04'][2]['means']==fc[11]
 pt.append([len({(r['variable'],r['modelo']) for r in matrix}),*[sum(u in r['observacion'] for r in cat.values()) for u in ['equipo-encuentro']],sum(k.startswith('EXP') for k in cat),sum('encuentro' in r['observacion'] for r in cat.values()),sum(r['estado']==N and r['variable'].startswith('EXP') for r in matrix),sum(r['estado']==N and r['naturaleza']=='proporción' and r['modelo']=='CM-03' for r in matrix),ok])
 core=series([2,4,6])['profile'];fixed=series([2,4,None],window=2)
 evidence['core']=core;evidence['fixed']=fixed
 rg=[[dom.dominio(cat['OFF-01']['naturaleza'],x) for x in [0,4,-1,2.5,True]],[core['procedimientos']['ED-02.01']['valor'],core['cobertura']['conteos'][3]],[a['value'],a['sets']['D'],a['sets']['S'],int(a['observations']['M1']['rev'])],[fixed['sets']['S'],fixed['sets']['VS'],fixed['value'],F(fixed['n'],len(fixed['sets']['S']))],[w['mean'],w['ess']],epc['fe7'],epc['fe5'],[epc['future'],*[i['es'] for i in epc['missing']]]]
 return {name+str(i).zfill(2):x for name,values in [('FC-',fc),('PT-MC',pt),('RG-MC',rg)] for i,x in enumerate(values,1)},matrix,evidence
if __name__=='__main__':
 r,ma,ev=run();save(sys.argv[1]+'.json',dict(results=r,matrix=ma,trace=ev));save(sys.argv[1]+'_pid.json',os.getpid())

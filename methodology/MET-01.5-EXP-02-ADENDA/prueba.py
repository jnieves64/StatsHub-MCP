from contexto import *
from adaptar import *
from pre import Z,load,save,sha
import sys,json,copy
f=load(Z/'fixtures.json')
def calc(rs,**kw):return estimate(rs,[r['id'] for r in rs],**kw)
def single(x,t,tag=None):
 return row(1,'S',x,t,unit='kg' if tag=='kg' else 'min',precision='rounded' if tag=='rounded' else 'exact')
def test():
 cut=f['cut'];start='2026-01-01T00:00Z'
 games=[dict(id=i,linked=True,end=start) for i in range(20)]
 rev=[dict(id=i,avail=start,rev=1,z=z) for i,z in enumerate(f['states'])]
 g=frame(games,rev,cut)
 same=frame(games[:1],[rev[0]]*2+[rev[0]|dict(z='N',rev=2,avail='2026-01-11T00:00Z')],cut)
 conflict=frame(games[:1],[rev[0],rev[0]|dict(z='N')],cut)
 limited=frame([games[0],games[1]|dict(linked=False),games[2]|dict(end=cut)],rev,cut)
 empty=frame([],[],cut);unknown=frame(None,[],cut)
 part=intervals(f['segments'],90)
 clocks=[clock(f['clock'][0]),clock(f['clock'][1],conv='elapsed')]
 from casos import dated
 rows=[dated(row(i,*v),i) for i,v in enumerate(f['production'])]
 initial=copy.deepcopy(rows)
 p=calc(rows)
 cases=[single(*v) for v in f['cases']]
 rr=[single(*v)|dict(id=k) for k,v in zip('ABCD',f['pairs'])]
 h=calc(rr)
 d=[row(i,'S',3,75) if i<12 else row(i,'B',1+i%2,20) for i in range(20)]
 profiles=[calc([r for r in d if r['z'] in group]) for group in ['SB','S','B']]
 s,b=profiles[1:]
 zero=calc([row(1,'S',1,2),row(2,'U',None,0),row(3,'Q',None,None),row(4,'B',None,30)])
 quadratic=div(sum(y*y*v for y,v in zip([90,45,15],p['rates'])),10350)
 badfactor=dict(kind='COMPOSITE',parts=['FUNCTIONAL',dict(kind='COMPOSITE',parts=['EXPOSURE'])])
 context=['game','team','REG','nominal']
 ev=dict(context=context,out='A',time=50,entry=5,z='B',rev=1)|{'in':'B','return':False}
 check=lambda v:events([ev|v],context,90)
 exits=[stay(t,z,'lesión' if t==60 else None) for t,z in f['exits']]
 r=dict(roles=dict(x=.8,y=.7),version=1,evidence='synthetic',events=['g'],available=cut,until='2027-01-01T00:00Z',nominal='P',played='D')|{'from':'2025-01-01T00:00Z'}
 ok=lambda **v:role(r|v,cut,'goal')
 ref=dict(entity='J',period='REG',mode='REAL',unit='jugador-encuentro',scope='A',version='1.0',cut=cut)
 ctx=ref|dict(evidence='fixture',denominator='EXP-01',aggregate=True,available=start,dimension='min',proof=True)
 def rate(k,x,y,**kw):return apply(k,1,x,y,ref,ctx|kw)
 prop=lambda x,y:apply('OFF-02',2,x,y,ref,ctx|dict(success=True,dimension='opportunity',denominator='OFF-01'))
 x,y,t=f['shots']
 dist=[(z,F(a),v) for z,a,v in f['mix']]
 mix1=mix(dist);cdf=list(mix1['cdf'].values())
 both=mix([('S',F(1,2),90),('N',F(1,2),0)])
 fixed=mix([('S',1,45)])
 real=f['commercial'].copy();rule=dict(version=1,start=1,end=3,operator='synthetic',market='OFF-01',action='sum',compatible=True,eligible=True,evidence='fixture')
 com=lambda **kw:commercial(real,rule|kw,2)
 value=com()['value']
 ids=[r['id'] for r in rows]
 out=integrated(rows,ids)
 revout=integrated(rows[::-1],ids)
 bm=out['outputs'][4];cfg=bm['config']
 identity=[bm==revout['outputs'][4]]+[m.hid(cfg|{k:v})!=bm['hc'] for k,v in [('denominator','s'),('convention',['elapsed']),('mode','other')]]+[integrated([rows[0]|{k:v}]+rows[1:],ids)['outputs'][4]['hm']!=bm['hm'] for k,v in [('t',80),('revision',2),('x',None)]]
 fe=[g['ip'],g['bounds'],part['values'],[j['value'] for j in clocks],p['es'],list(map(pair,cases)),[''.join(h['pairs']),h['es'][4],h['coverage'],h['minutes'],h['excluded_x'],h['excluded_m']],[*p['es'][3:5],quadratic],p['ess'],[[j['duration'],j['event']] for j in exits],[ok(available='2026-01-10T'+a+'Z') for a in f['minutes']]+[ok(events=['goal'])],[rate('OFF-01',x,t),rate('OFF-02',y,t),prop(y,x)],mix1['values'],joint([('S',F(1,2),a,b1) for a,b1 in f['joint']]),[value,*real,com(evidence=None)],identity]
 pt=[
 [len(same['A']),bool(conflict['issues']),same['states'][0]=='S'],
 [len(limited[k]) for k in ('U','E','C','A')],
 [unknown['ip'][-1],empty['ip'][-1],unknown['bounds']],
 [''.join(dict.fromkeys(g['states'].values())),frame(games[:1],[],cut)['states'][0],conflict['states'][0]=='Q'],
 [*fe[:2],empty['ip'][0]],
 [*[len(v['pairs']) for v in profiles],s['minutes'],b['minutes'],s['es'][1],b['es'][1],s['es'][4],b['es'][4]],
 [fe[2],intervals([(0,25),(40,65)],90,True)['values'][0],intervals([(0,30),(30,60)],90)['values'][0]],
 [intervals(a,90) for a in [[(2,1)],[(1,99)],[(-1,1)],[(0,float('inf'))],[(0,1),(2,3)]]],
 [fe[3],clock(3600,'s',convert=True)['value'],clock(30,period='ET')['period']!=clocks[0]['period'],clock(0)['interval']],
 fe[4],[zero['es'][2],len(zero['structural']),initial==rows],
 [calc(rows,var='DIS-04'),calc(rows,q=0),pair(single(-1,4))],
 [fe[5],cases[6]['xstate'],(cases[6]|dict(xstate='ABSENT'))['xstate']],fe[6],
 [calc([cases[i]])['states'][4] for i in (2,5,3,0)],
 [fe[7],div(sum(i*j for i,j in zip(p['rates'],[90,45,15])),150),calc(rows,factor=badfactor)['es'][5]],
 [fe[8],*[calc([single(1,5)|dict(w=w)])['es'][5] for w in (0,None,-1,float('nan'))],calc([j|dict(w=2*j['w']) for j in rows[:3]])['es'][5]],
 [len(events([ev,ev],context,90)),check({'in':'A'})],
 [check(v) for v in [dict(context=['other']),dict(entry=60),{'return':True},dict(z='U'),dict(time=100)]],
 [fe[9],stay(30,'OTHER_EXIT')['event'],stay(40,'UNKNOWN_EXIT')['event'],exits[1]['censored'],exits[0]['reason']=='lesión'],
 [ok(),ok(roles={'a':1.2}),compare(r,'x',cut,'goal'),compare(r,'z',cut,'goal'),compare({},'x',cut,'goal'),compare(r,'x',cut,'goal',False)],
 [fe[10],ok(version=None),ok(evidence=None)],
 [fe[11],prop(3,2),rate('DIS-01',2,1),apply('DIS-04',5,.5,None,ref,ctx)],
 [rate('OFF-01',2,60)==3,*[rate('OFF-01',1,1,**{k:v}) for k,v in [('entity','T'),('period','ET'),('mode','X'),('dimension','s'),('scope','B')]],rate('OFF-01',1,-1),rate('OFF-01',1,1,aggregate=False),rate('OFF-01',1,1,available='2027'),apply('OFF-02',2,1,2,ref,ctx|dict(proof=False,dimension='opportunity',denominator='OFF-01'))],
 [fe[12],mix1['mass'][0],cdf==sorted(cdf),quant(mix1,F(1,2)),mix1['within']+mix1['between']],
 [*[mix([('S',v,1)]) for v in [-1,float('inf'),.6]],mix([('N',1,2)]),mix([('N',1,0)])['values'][-1]],
 [fe[13],joint([(*a,v) for a,v in zip(dist,[s['es'][4],b['es'][4],0])])[0]],fe[14],
 [com(evidence=''),com(version=2),com(start=4),com(compatible=False),len(set(settlements))==6],
 [identity,out['profile']['estado']=='VALID' and [v['value'] for v in out['outputs']]==p['es'],len(out['sample'])==64,initial==rows]]
 left,right=calc(rows[:1]),calc(rows[1:])
 ex=[out==revout,div(sum(a['es'][4]*a['minutes'] for a in [left,right]),150),calc([single(2,.25)])['es'][4],[pair(cases[3]),pair(cases[4]),calc([cases[4]])['es'][0]],[calc([single(5,60)])['es'][4],calc([row(1,'S',5,3600,unit='s')],unit='s',q=5400)['es'][4],pair(row(1,'S',5,3600,unit='s'))],[fixed['values'][0],both['values'][0],fixed['values'][2],both['values'][2]]]
 return dict(FE=fe,PT=pt,EX=ex),out
if __name__=='__main__':
 got,out=test()
 save('salida_'+sys.argv[1]+'.json',out)
 save('casos_'+sys.argv[1]+'.json',got)

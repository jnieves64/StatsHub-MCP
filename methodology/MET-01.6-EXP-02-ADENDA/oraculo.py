from custodia import *
from fractions import Fraction as F
import math
def equal(x,y):
 if isinstance(y,list):return isinstance(x,list) and len(x)==len(y) and all(equal(u,v) for u,v in zip(x,y))
 if type(y)==bool or type(x)==bool:return x is y
 if isinstance(y,float):return math.isclose(float(x),y,abs_tol=1e-9,rel_tol=1e-8)
 try:return F(x)==F(y)
 except (TypeError,ValueError):return x==y
def buildA():
 old=lambda k:json.loads((W/'dos'/(k+'.json')).read_bytes())
 adv=old('baseline');ctrl=old('baseline_rutas');extra=old('baseline_extra')
 assert len(adv)==22
 first={k[5:]:v['copia'] for k,v in adv.items()}
 first.pop('03.4-0')
 for k in ['03.4-1','02.4-3']:first[k]=extra['PC-MC'+k]
 assert len(first)==23 and all(F(first[k])==4 for k in ('03.4-1','02.4-3'))
 cases={}
 def case(name,id,target,before,after,**changes):
  cases[name]=dict(id='PC-MC'+id,target=target,baseline=before,oracle=after,changes=changes)
 b='INVALID';u='INCOMPLETE';n='NOT_APPLICABLE'
 case('AC-01','09.joint','adjust','3/2',n,tags=[],x='3/4',factor=2)
 case('joint','09.joint','P','5/8','5/8')
 for name,q in [('a',dict(base='base-incompatible')),('b',dict(eligible='no')),('ok',{}),('missing',dict(base=None)),('noeligible',dict(eligible=None))]:
  case('AC-02'+name,'09.joint','coefficient',.5 if name in ('a','b','ok') else u,.5 if not q else b if name in ('a','b') else u,eta=0,proof=q)
 for name,q in [('a',dict(scale='minutos')),('b',dict(unit='jugador-encuentro')),('c',dict(version='incompatible')),('ok',{})]:
  case('AC-03'+name,'16.ok','transfer',10,b if q else 10,transfer=q)
 for key in ['time','future','proof']:case('transfer-'+key,'16.'+key,'transfer',u,u)
 for id in ['15.(16, [])',"15.(16, ['home'])"]:
  v=b if 'home' in id else '88/5'
  case('adjust'+id,id,'adjust',v,v)
 case('AC-04','13.6True','mix','TypeError',b,weights=2)
 case('AC-05','13.6True','signal','ValueError',b,available='fecha invalida')
 case('externo','13.6True','mix','191/12','191/12')
 for id,v in [('04.future',4),('04.unknown',u)]:case(id,id,'signal',v,v)
 for name,id,v,time in [('AC-06','19.0','ValueError','fecha invalida'),('total','19.0',26,0),('tercero','19.1',b,0),('liga','20.league',b,0),('sinTiempo','19.0',u,None)]:
  case(name,id,'total',v,b if name=='AC-06' else v,operation='total',**({'frame':dict(id='m',game='M0',teams=['A','B'],time=time)} if time!=0 else {}))
 fit=dict(X=[[1],[1]],y=[2,4],offset=[1,2],weights=[1,1],ids=[0,1],binomial=False,edges=None)
 neg=old('fixtures')['design']
 for key,design in [('FC15',fit),('PT09',fit|dict(X=[row+[row[1]] for row in neg],y=[6,2,12,4],offset=[1]*4,weights=[1]*4,ids=list(range(4))))]:
  case(key,'13.6True','fit','SIN_RUTA',2 if key=='FC15' else b,eta=None,method='fit',training=design,metadata=dict(id=key,source='sintético',available='2026-01-09T12:00:00Z',unit='encuentro',scale='eventos',schema='intercept' if key=='FC15' else 'duplicate',penalty=0,link='log',target=[1] if key=='FC15' else design['X'][0],e=1))
 inputs=old('fixtures_correctivos')
 keys=set(first)|set(ctrl)|{x['id'][5:] for x in cases.values()}
 spec=A.read_text('utf8')
 return dict(adversarios=first,complementos=ctrl,controles=['01.control','02.4-0','03.4-0','04.original','14.ok','16.ok','19.0'],residuales=cases,inputs={i:inputs['PC-MC'+i] for i in keys},comparador='Fraction exacta, estados literales, log/exp abs 1e-9 rel 1e-8',beta=math.log(2),gradiente=1e-8,dispersion='121/48',primarios='AC-01 AC-02a AC-02b AC-03a AC-03b AC-03c AC-04 AC-05 AC-06'.split(),reglas=spec.split('## 4.')[1].split('## 7.')[0])
if __name__=='__main__':
 assert not (W/'sello.json').exists()
 save('plan.json',buildA())
 assert refs()==get('fuentes.json')['refs']
 save('sello.json',dict(utc=stamp(),hashes={f.name:sha(f.read_bytes()) for f in W.iterdir() if f.is_file()},referencias=sha(dump(refs()).encode())))

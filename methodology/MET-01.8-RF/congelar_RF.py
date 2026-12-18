from pathlib import Path
from copy import deepcopy
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
W=Path(__file__).resolve().parent
def read(n):return json.loads((W/n).read_bytes())
def write(n,x):(W/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=True,indent=2),encoding='utf8')
original=read('casos_utf8.json')|read('casos_adicionales.json')|read('casos_tabla.json')
demo=read('demo/entrada_probabilistica.json')
cases={}
def cp(k):return deepcopy(original[k]['input'])
def add(k,q,e):cases[k]={'input':deepcopy(q),'expected':e}
def reject(state):return dict(state=state,decision='ABSTAIN',mean=None,variance=None,prob={},query_states={})
def valid(mu,var,prob=None,decision='EMIT'):return dict(state='ZERO' if not F(mu) else 'OBSERVED',decision=decision,mean=mu,variance=var,prob=prob or {},query_states={})
with localcontext() as ctx:
 ctx.prec=220
 r=D('1e100');mu=D(2);p=r/(r+mu)
 p0=(r*p.ln()).exp();p1=p0*r*(1-p)
 nb=[str(p0),str(p1),str(p0+p1)]
q=cp('FP-02.base');q['candidate']['r']='1e100';q['queries']=[dict(op='pmf',k=0),dict(op='pmf',k=1),dict(op='cdf',k=1)]
add('RF-MP01.1',q,valid('2',str(F(2)+F(4,10**100)),dict(enumerate(nb))))
q=deepcopy(demo[0]);q['source']['input']['o']['start']='2026-01-11T18:00:00Z';add('RF-MP02.1',q,reject('INVALID'))
q=cp('FP-04.base');q['candidate']['basis']['available']='2026-01-11T00:00:00Z';add('RF-MP02.2',q,reject('INCOMPLETE'))
q=cp('FP-05.base');q['candidate']['rows'][0]['scale']='fracci\u00f3n';add('RF-MP02.3',q,reject('INVALID'))
q=cp('FP-05.base');q['candidate']['rows'][0]['end']='2026-01-11T00:00:00Z';add('RF-MP02.4',q,reject('INVALID'))
q['candidate']['rows'][0].update(x='malformed',w='malformed',scale='malformed');q['source']['value']='5/3';add('control.future_exclusion',q,valid('5/3','8/9',{'0':0,'1':'2/3','2':0,'3':'1/3','4':0,'5':'1/3','6':'2/3','7':'2/3'}))
q=deepcopy(demo[4]);q['candidate']['parts'][0]['decision']='ABSTAIN';add('RF-MP03.1',q,valid('189/100','37449/10000',decision='ABSTAIN'))
q=deepcopy(demo[4]);q['candidate']['parts'][0]['scale']='fracci\u00f3n';add('RF-MP03.2',q,reject('INVALID'))
add('RF-MP03.3',cp('FP-06.mix'),reject('INVALID'))
# Contract-compatible successors of legacy synthetic participation and bases.
successors={}
def basis_date(candidate):
 if isinstance(candidate.get('basis'),dict):
  candidate['basis']['available']=candidate['available']
 for part in candidate.get('parts',[]):basis_date(part)
for k,item in original.items():
 q=deepcopy(item['input']);c=q['candidate']
 if not isinstance(c,dict):continue
 if c.get('model')=='MP-05' and not c.get('combination_authorized'):
  o=q['objective'];o.update(unit='PLAYER_MATCH',player='J-RF',role='punta',regime='ALL')
  q['source']['estimand']='conditional' if c.get('conditional') else 'scenario'
  for part in c['parts']:
   part.update({key:o[key] for key in ('player','team','game','league','season','unit','contract','var','period','start')})
   part.update(scale=q['source']['scale'],estimand='conditional',decision='EMIT',state='ZERO' if part.get('z') in ('U','N') else 'OBSERVED')
  basis_date(c)
  successors[k]={'input':q,'expected':deepcopy(item['expected']),'reason':'PLAYER_MATCH and explicit synthetic component contract; mathematical expectation unchanged'}
 elif isinstance(c.get('basis'),dict):
  basis_date(c)
  successors[k]={'input':q,'expected':deepcopy(item['expected']),'reason':'Explicit synthetic basis availability, same mathematics'}
# Positive input matching all producer identifiers, with empirical record dating and historical match identity.
q=deepcopy(demo[0]);add('control.CM',q,valid('15','15'))
q=cp('FP-05.base')
for i,row in enumerate(q['candidate']['rows']):row.update(game='H'+str(i),end='2025-12-31T00:00:00Z',scale='eventos')
add('control.historical_identity',q,deepcopy(original['FP-05.base']['expected']))
q=deepcopy(demo[4]);add('control.MI',q,valid('189/100','37449/10000'))
q=cp('FP-06.mix');q['source']['estimand']='collective';c=q['candidate'];c.update(combination_authorized=True,estimand='collective');c.pop('structural');c.pop('exclusive');c.pop('complete')
for part in c['parts']:
 part.pop('z');part.update(estimand='collective',scale='eventos',decision='EMIT',state='OBSERVED')
 if part['id']=='U':part.update(mean=0,model='MP-01',hypothesis=True,state='ZERO')
add('control.generic_collective',q,valid('189/100','37449/10000'))
# Explicit invalid state, future candidate and inactive abstention.
q=deepcopy(demo[4]);q['candidate']['parts'][0]['state']='INVALID';add('control.component_invalid',q,reject('INVALID'))
q=deepcopy(demo[4]);q['candidate']['parts'][0].update(available='2030-01-01T00:00:00Z',mean='invalid');add('control.component_future',q,reject('INCOMPLETE'))
q=deepcopy(demo[4]);q['candidate']['parts'].append(dict(id='inactive',weight=0,decision='ABSTAIN'));add('control.component_zero_weight',q,valid('189/100','37449/10000'))
q=deepcopy(demo[4]);q['candidate']['parts'][0]['estimand']='scenario';add('control.component_estimand',q,reject('INVALID'))
q=cp('FP-04.base');q['candidate']['basis']['available']='2025-12-31T00:00:00Z';add('control.basis_known',q,deepcopy(original['FP-04.base']['expected']))
add('control.NB2',cp('FP-02.base'),deepcopy(original['FP-02.base']['expected']))
if __name__=='__main__':
 write('casos_RF.json',cases);write('sucesores.json',successors);write('oraculo_NB2.json',{'precision':220,'formula':'p=r/(r+mu); P0=exp(r ln p); P1=P0*r*(1-p)','probabilities':nb})

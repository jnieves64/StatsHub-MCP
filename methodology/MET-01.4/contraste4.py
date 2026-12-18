"""Contraste adicional de ventanas por enumeración exhaustiva pequeña."""
from base4 import *
import itertools
from fractions import Fraction as F
def oracle():
 # Cada posición se representa como ausente del marco recibido, no elegible,
 # elegibilidad desconocida, elegible sin valor, o elegible con valor.
 for labels in itertools.product('AXQIV',repeat=3):
  D=[j for j,v in enumerate(labels) if v!='A']
  E=[j for j,v in enumerate(labels) if v in ('V','I')]
  for policy,pool in [('EXPECTED',[0,1,2]),('LAST',E),('FIXED',D)]:
   keep=[j for j in reversed(pool)][:2]
   chosen=[j for j in range(3) if j in keep and labels[j] in 'VI']
   rows=[j for j in chosen if labels[j]=='V']
   yield [''.join(labels),policy,D,E,chosen,rows,F(len(rows),2)]
def execute():
 expected=list(oracle())
 save(X/'contraste_oraculo.json',expected)
 from motor4 import obs,cfg,universe,sample,integrate,Y,N,U
 outputs=[]
 for states,w,d,e,s,v,rate in expected:
  rr=[]
  for j,l in enumerate(states):
   if l=='A':continue
   value=None if l=='I' else j
   rr.append(obs(j,value,f'2026-02-0{j+1}T00:00Z',f1={'Q':U,'X':N}.get(l,Y)))
  c=cfg(window=w,n=2)
  u=universe(rr,list('012'),c)
  sm=sample(u,c)
  got=[list(map(int,sm['sets'][k])) for k in ['D','E','S','VS']]
  assert got==[d,e,s,v] and sm['coverage'][6]['valor']==rate
  p=integrate(sm)
  assert p['estado']=='VALID' and p['cobertura']['conteos'][3]==len(v)
  if v:assert p['procedimientos']['ED-02.01']['valor']==F(sum(v),len(v))
  outputs.append(dict(estados=states,ventana=w,conjuntos=got,IC07=str(rate),n_perfil=len(v),estado='PASS'))
 save(X/'contraste_ventanas.json',outputs)
 print(len(outputs))
if __name__=='__main__':execute()
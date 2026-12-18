from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from preservar import *
from fractions import Fraction as F
e=read(A/'esperados.json')
base=dict(es=e['FE'][4],pairs=['0','1','2'],coverage='3/4',minutes=150,mean=3,valid=['0','1','2'],requested=4,linked=True,values=[[2,1],[3,1],[4,1]])
partial=base|dict(es=[9,3,'9/4',9,'15/2',8],pairs=['1','2'],minutes=60,coverage='1/2',production=4,excluded=0,state='INCOMPLETE')
assert F(90*5,60)==F(15,2) and F(90*12,135)==8
out={'normal':base,'precision':base,'live':'INVALID','frames':'INVALID','no_date':'INCOMPLETE'}
for field in ['unit','conv']:
 for prefix in ['missing','late','wrong']:
  out[prefix+'_'+field]=partial|dict(state='INVALID' if prefix=='wrong' else 'INCOMPLETE')
for name in ['future','noend','late_end']:
 for suffix in ['','_reverse']:out[name+suffix]=base|dict(same=True)
for z in ['U','N','Q']:
 out[z]=dict(es=[5,'5/2','5/3',9,'15/2',8],pairs=['1','2'],valid=['1','2'],coverage='1/2',opportunity='3/4',conflict=['0'] if z!='Q' else [],mean='5/2',requested=4,values=[[2,1],[3,1]],original=[z,5,90,'min','nominal'],linked=True)
save('objetivos.json',out)
save('sello_adenda.json',{k:sha(A/k) for k in ['objetivos.json','congelar_adenda.py','residuos.py','esperados.json','pc.json','fixtures.json','casos.py','prueba.py']})

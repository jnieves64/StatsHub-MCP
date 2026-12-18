from pre import *
from fractions import Fraction as F
from math import log
def expected():
 I,B,N='INCOMPLETE','INVALID','NOT_APPLICABLE'
 p=F(16);c=F(14);b=F(12);a=F(1,2)
 combo=a*p+(1-a)*c;mul=p*c/b
 mix=(3*combo+mul)/4
 disp=(3*(combo-mix)**2+(mul-mix)**2)/4
 fe7=['AB',7,135,F(90*7,135),F(2,4),2,30]
 fe5=[9,3,F(9,4),F(22,3),F(27,5),F(32,5)]
 omit=[9,3,F(9,4),9,F(15,2),8]
 fc=[[1,4],[F(52,4),F(40,3),F(16,6),3,3],['A/M2',3,F(1,3),10,13,False],[p,combo,mul,p/b,c/b],[16,15,N],[B,True],[F(20,16),F(200,16)],[10,8],[7,9,2,F(2,7),F(1,2)],[13,3],[B,2,3,'ABSTAIN'],[F(3,4),F(5,8)],fe7,[15,16],[2,log(2),[2,4],True],[mix,disp],[26,None],[6,F(1,2),'ABSTAIN','insuficiente']]
 pt=[[B,B,'ABSTAIN','ABSTAIN','EMIT'],[1,B,I],[[14,2,F(40,3)],N,B,I,B,B],[I,B,N],[16,14,B,I],['ZERO',I,B,B],[15,B],[3,True,[log(24)/2,log(2)/2,log(3)/2],[6,2,12,4]],[B,B,I,'ZERO'],[F(5,8),log(5/3),I,F(1,2)],[[1.5,I,I]]*2,[B,I,N],[I,B,B,N],[2,N,B],[12,B,I,I],[[N,B,B,I],F(3,4),F(5,8),F(1,3)],[I,I,N,B],[True,True,True],[16,12,N,B,15],[15,I,B,B,B],[B,N,N,B,26,None],['OBSERVED',1,B,'ABSTAIN'],[True]*7,[384,54,10,48,60,3,True]]
 rg=[[True,True,False,False,False],[4,3],[4,['M1'],['M1'],1],[['M2','M3'],['M2'],4,F(1,2)],[13,F(8,3)],fe7,fe5,[True,omit,omit]]
 return json.loads(dump({name+str(i).zfill(2):v for name,group in [('FC-',fc),('PT-MC',pt),('RG-MC',rg)] for i,v in enumerate(group,1)}))
def freeze():
 t=P.read_text('utf8')
 rows={}
 goals=expected()
 for l in t.splitlines():
  if re.match(r'^\| (FC-|PT-MC|MUT-MC|RG-MC|CA-MC)\d\d ',l):
   k,*v=map(str.strip,l.split('|')[1:-1])
   rows[k]=dict(entrada=v[0],regla=v[-1],source=P.name,comparador='rtol 1e-8 atol 1e-9; gradiente <=1e-8' if k in ('FC-15','PT-MC08','PT-MC10','PT-MC11') else 'exacto')
   if k not in goals:goals[k]=v[-1]
 assert len(rows)==len(goals)==70
 save('fixtures.json',dict(casos=rows,common=t.split('## 4.')[1].split('## 5.')[0],seed=1601,design=[[1,-1,1],[1,-1,-1],[1,1,1],[1,1,-1]],detectors=['FC-01','FC-03','FC-04','FC-06','PT-MC09','FC-12','PT-MC20','FC-11']))
 save('expectativas.json',goals)
 save('sello_oraculos.json',{k:sha((W/k).read_bytes()) for k in ['fixtures.json','expectativas.json','oraculo.py']})
if __name__=='__main__':freeze()

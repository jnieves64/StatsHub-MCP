from fractions import Fraction as F
from decimal import Decimal
from pathlib import Path
import json,hashlib
Z=Path(__file__).resolve().parent
a,b,c='NOT_APPLICABLE','INVALID','INCOMPLETE'
data=dict(states='S'*10+'B'*4+'U'*3+'NNQ',segments=[[0,45],[30,75]],clock=[90,99],production=[['S',4,90,1],['S',3,45,2],['B',2,15,3],['U',None,0,None]],pairs=[[4,90],[3,45],[2,0,'rounded'],[None,30]],cases=[[0,1],[1,1],[0,0],[1,0],[1,0,'rounded'],[1,None],[None,2],[1,-1],[1,2,'kg']],exits=[[60,'SUBSTITUTED'],[90,'MATCH_END'],[40,'DISMISSED']],cut='2026-01-10T12:00Z',minutes=['11:59','12:00','12:01'],shots=[5,2,60],mix=[['S','7/10',75],['B','9/50',25],['N','3/25',0]],joint=[[90,2],[30,6]],commercial=[2,3])
fe=[['10/19','14/19','5/7','4/7','5/19','19/20'],['7/10','3/4'],[75,90,15],[90,99],[9,3,'9/4','22/3','27/5','32/5'],['ZERO','OBSERVED',a,b,c,c,c,b,b],['AB','14/3','1/2',135,2,30],['22/3','27/5','105/23'],['50/23','18/7','25/9'],[[60,1],[90,0],[40,2]],[True,True,False,False],['15/2',3,'2/5'],[57,4050,801,float(Decimal(801).sqrt()),'22/25','1425/22'],[2,'8/3',-60],[5,2,3,'UNRESOLVED'],[True]*7]
assert F(16*90,225)==F(32,5) and F(525*90,10350)==F(105,23)
assert F(225**2,18225)==F(25,9) and F(22500,10350)==F(50,23)
assert F(70*75**2+18*25**2,100)-57**2==801
pt=[[1,True,True],[1,0,0,1],[c,a,c],['SBUNQ','Q',True],[*fe[:2],a],[20,12,8,900,160,3,'3/2','18/5','27/4'],[fe[2],50,60],[b]*5,[fe[3],60,True,None],fe[4],['1/2',1,True],[a,b,b], [fe[5],'NULL','ABSENT'],fe[6],[a,c,b,'ZERO'],[fe[7],'27/5',b],[fe[8],a,c,b,b,'32/5'],[1,b],[b]*5,[fe[9],3,'UNKNOWN',True,True],[True,False,'MATCH','NO_MATCH','UNKNOWN',a],[fe[10],False,False],[fe[11],b,180,'1/2'],[True]+[b]*8+[c],[fe[12],'3/25',True,75,801],[b,b,b,b,a],[fe[13],'39/16'],fe[14],['UNRESOLVED']*4+[True],[fe[15],True,True,True]]
ex=[True,'27/5',720,[b,c,1],['15/2','15/2',b],[45,45,0,2025],True,True]
for name,obj in [('fixtures',data),('esperados',dict(FE=fe,PT=pt,EX=ex))]:
 (Z/(name+'.json')).write_text(json.dumps(obj),encoding='utf8')
(Z/'sello.json').write_text(json.dumps({k:hashlib.sha256((Z/k).read_bytes()).hexdigest() for k in ['plan.json','traza.json','fixtures.json','esperados.json','oraculo.py']}),encoding='utf8')

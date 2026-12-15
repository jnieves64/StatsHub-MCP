from fractions import Fraction as F
malos=[True,False,'1',float('nan'),float('inf'),float('-inf')]
dom=[('01','conteo',[0,1,25],[-1,2.5]+malos),('02','proporción',[0,0.5,1],[-0.01,1.01]+malos)]
ratios=[(9,10),(70,100)]
tasas=[(4,90),(3,45),(2,15)]
tiempos=[('H1',48),('H2',95),('ET',95),('PEN',121)]
partes=[('H1',0,48,6),('H2',48,98,7)]
jugadores={j:('M','T',n,None) for j,n in zip('ABCZ',[3,2,1,50])}
pases_ab={'A':('M','T',18,20),'B':('M','T',12,20)}
ab=('A','B','H2',10)
bc=('B','C','H2',30)
cadena=[ab,bc]
positivos=[[2],[1],[0],[3,60],[1,2],[6,16],[48,60],[4,6],[16,6,7,3],[13,6,7],[13,10,10,13],[6,3,2,1],[jugadores,cadena,'A','cadena',True],[7,2,5],[8,8]]
negativos=[[-1],[2],[-1],[3,0],[1,0],[17,16],[61,60],[7,6],[15,6,7,3],[14,6,7],[13,10,10,12],[7,3,2,1],[jugadores,[ab,('B','C','H2',5)],'A','cadena',True],[8,2,5],[8,7]]
esperados={'08':[(79,110,F(4,5)),(79,110,F(79,110))],
           '10':[(9,150,F(22,3)),(9,150,F(27,5))]}


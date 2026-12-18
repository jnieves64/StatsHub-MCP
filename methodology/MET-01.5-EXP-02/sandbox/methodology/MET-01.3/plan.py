"""Inventario declarativo. No llama al motor para construir expectativas."""
from base import *
from math import sqrt
import statistics as st
a,b,c,d,e,f=read('fixtures.json')
N='NOT_APPLICABLE'
I='INVALID'
U='UNVERIFIED'
L='INCOMPLETE'
t=[1,2,3,4,5]
nan=float('nan')
inf=float('inf')
cases=[]
def add(g,name,expected,op,*args):
    group=f'PT-D{g:02}' if g>0 else f'EX-D{-g:02}'
    cases.append((group,name,expected,op,args))
add(1,'20/18/16/14',[20,18,16,14,F(9,10),F(7,8),F(7,10),[13,1,1,2,2,1]],'cover',list(range(14))+['NULL','ABSENT','ABSENT',N,N,I])
add(1,'vacía',[0,0,0,0,N,N,N,[0]*6],'cover',[])
add(1,'sin elegibles',[2,1,0,0,F(1,2),N,F(0),[0,0,0,1,1,0]],'cover',[N,'ABSENT'])
add(2,'seis estados',[4,0],'clean',[4,0,'NULL','ABSENT',N,I])
for j,(k,x,ok) in enumerate([('OFF-01',True,False),('OFF-01',-1,False),('OFF-01','3',False),('OFF-11',1.2,True),('DIS-04',1.1,False),('DIS-04',0.25,True),('EXP-02',2,False),('EXP-01',-1,False),('EXP-05','ala',True),('EXP-06',{'periodo':'H2','minuto':4,'reloj':'local'},True),('EXP-07',{},False)]):
    add(2,k+str(j),[x] if ok else I,'one',k,x)
for g,op,values in [(3,'avg',[(a,2),([4],4),([3]*4,3),([],N)]),(4,'med',[(a,F(3,2)),(d,3)]),(5,'modes',[(a,[1]),([2,1,2,1],[1,2]),(d,d),(['b','a','b'],['b'])])]:
    for j,(x,v) in enumerate(values): add(g,op+str(j),v,op,x)
add(4,'P50',1,'quant',a,F(1,2))
for j,w in enumerate([[1,2,1],[1,-1,1],[nan,1,1],[inf,1,1],[1],[0]*3]):
    add(6,'pesos'+str(j),3 if not j else I,'weighted',[1,3,5],w)
for alpha,ref in [(0.1,[F(13,4),F(33,10)]),(0,[F(47,10)]*2),(-1,I),(0.5,I),(nan,I)]:
    add(7,str(alpha),ref,'robust',b,alpha)
add(7,'media',F(47,10),'avg',b)
add(7,'mediana',3,'med',b)
for g,sample,x,ref in [(8,False,a,F(8,3)),(8,False,[1],0),(8,False,[2]*4,0),(9,True,a,F(16,5)),(9,True,[1],N)]:
    add(g,str(x),ref,'var',x,sample)
for sample,v in [(False,sqrt(8/3)),(True,4/sqrt(5))]: add(10,str(sample),v,'sd',a,sample)
for x,scale,v in [(a,True,2/sqrt(5)),([0,0],True,N),([0,F(1,10**14)],True,sqrt(2)),(a,False,N)]:
    add(11,str(x)+str(scale),v,'cv',x,scale)
for k in ['conteo','duración','proporción']: add(12,k,F(8,5) if k=='conteo' else N,'dispersion',a,k)
for x,ref in [(a,1),(b,1),([1,1,1],0)]: add(13,str(x),ref,'mad',x)
add(13,'MAD_N',F(7413,5000),'madn',a)
add(13,'FD01',F(7,4),'iqr',a)
add(13,'FD02',F(7,4),'iqr',b)
fa=[[k,n,F(n,6)] for k,n in [(0,1),(1,2),(2,1),(3,1),(5,1)]]
add(14,'soporte y masa',fa,'freq',a)
add(14,'reconciliación',[6,1],'totals',a)
add(15,'F(t)',[F(v,6) for v in (0,1,3,4,5,5,6,6)],'curve',a)
add(15,'monotonía y saltos',True,'jumps',a)
for p,values in zip([0,25,50,75,90,100],[[0]*3,[1,1,F(2,3)],[2]*3,[3,3,F(14,3)],[8,6,8],[8]*3]):
    for m,v in zip(['Q-EMP','Q-LIN7','Q-HF8'],values): add(16,m+str(p),v,'quant',c,F(p,100),m)
for p in [-1,2,nan,0.5]: add(16,str(p),2 if p==0.5 else I,'quant',[2]*4,p)
add(16,'método desconocido',I,'quant',a,0.25,'otro')
# Las referencias originales de FD-01 se mantienen en referencias.json.
for g,r,x,adj,v in [(17,3,d,False,0),(17,3,[1,2],True,N),(17,3,[0]*5,False,N),(17,3,[1],False,N),
                     (18,4,[1,2,3],True,N),(18,4,[1]*5,False,N),(18,4,[1],False,N)]:
    add(g,str(x),v,'shape',x,r,adj)
add(19,'ceros válidos',F(1,6),'zero',a+['ABSENT','NULL'])
for threshold,ref in [(2,[2,3,1,4,3]),(1.5,[3,3,0,3,3])]:
    add(20,str(threshold),ref,'line',a,threshold)
    add(20,'partición'+str(threshold),6,'partition',a,threshold)
add(21,'FD06',[3,150,50,F(27,5),F(22,3),9],'exposure',f)
add(21,'segundos',I,'exposure',f,'segundos')
for x,v in [([[0,0]],U),([[3,0]],U),([[2,None]],L),([[2,-1]],I)]: add(21,str(x),v,'exposure',x)
for fn in ['avg','med','var']:
    add(23 if fn=='var' else 22,fn,[N,N,1,1,1] if fn=='var' else [N,N,2,3,4],'roll',d,t,3,fn)
add(22,'hueco',[N,N,L,L,4],'roll',d,[1,2,4,5,6],3,'avg')
add(22,'sin ventana',[N]*5,'roll',d,t,6,'avg')
add(22,'sin futuro',[N,N,2,3,F(107,3)],'roll',[1,2,3,4,100],t,3,'avg')
add(24,'FD05',[1,5,4,4,False],'compare',e,[0,5],[5,10])
add(24,'solapamiento',[2,4,2,1,True],'compare',d,[0,3],[2,5])
add(24,'cero',[0,3,3,N,False],'compare',[0,3],[0,1],[1,2])
for k,v in [(None,1),(1,F(2,5)),(2,F(-1,10)),(0,I),(-1,I),(5,I),(1.5,I),(True,I)]:
    add(25,repr(k),v,'temporal',d,t,k)
add(25,'constante',N,'temporal',[1]*5,t,1)
add(25,'eje',I,'temporal',d,t,1,'otro')
add(25,'calendario discontinuo',L,'temporal',d,[1,2,4,5,6],1,'calendario')
add(25,'desorden',I,'temporal',d,t[::-1],1)
add(26,'cambio descriptivo',[4,'DESCRIPTIVE'],'change',e)
add(27,'Tukey',[F(9,4),4,F(7,4),F(-3,8),F(53,8)],'fences',b)
add(27,'señal',[20],'extremes',b)
add(27,'Z',[15.3/sqrt(272.1/9),F(22933,2000)],'scores',b,20)
add(27,'denominadores',[N,N],'scores',[1,1],1)
add(27,'original',b.copy(),'immutable',b)
for prefix,n in zip('OFF DIS DEF DCP GK TER EXP'.split(),[12,10,10,8,6,8,10]):
    for i in range(1,n+1):
        k=f'{prefix}-{i:02}'
        ed=[1,4,10] if k in ('EXP-06','EXP-07') else [1,2,4,10] if k in ('EXP-04','EXP-05') else [1,2,3,4,5,6,8,9,10] if prefix=='EXP' or k in ('OFF-11','OFF-12','DIS-04','DIS-07','GK-06') else list(range(1,11))
        add(28,k,ed,'applicable',k)
for key in ['desconocida','duplicado','version','revision','modalidad','unidad','iguales']:
    add(28,key,[2,2] if key=='iguales' else I,'identity',key)
add(29,'diez indicadores',[1,F(1,2),F(16,5),F(1,2),F(1,6),2,F(8,3),F(3,8),0,F(8,3)],'integrated',a)
add(29,'procedencia y alcance',True,'schema',a)
add(29,'estados',[N,I,U,L],'states')



# Oráculo adicional de forma sobre [0,0,0,1], independiente de FD-01.
# m2=3/16, m3=3/32, m4=21/256.
z=[0,0,0,1]
for g,r,v,va in [(17,3,2/sqrt(3),2),(18,4,F(-2,3),4)]:
    add(g,'descriptiva auxiliar',v,'shape',z,r)
    add(g,'ajustada auxiliar',va,'shape',z,r,True)
add(17,'reflexión',-2/sqrt(3),'shape',[1,1,1,0],3)
for j,x in enumerate([a[::-1],[5,1,0,2,1,3]]):
    add(-1,str(j),[2,F(3,2),F(16,5),fa,1],'unordered',x)
for j,(x,s,r) in enumerate([(d,1,F(2,5)),(d[::-1],-1,F(2,5)),([1,5,2,4,3],F(3,10),F(-7,10))]):
    add(-2,str(j),[s,r],'order',x)
for scale in [1,3]:
    add(-3,str(scale),[F(scale,4),F(scale**2,4),2,2/sqrt(3),F(-2,3),scale],'scale',[v*scale for v in z])
add(-4,'media SS frecuencias',[2,16,fa],'combine',a[:2],a[2:])
for op,v in [('avg',10**12+2),('var',1),('pop',F(2,3))]: add(-5,op,v,op,[10**12+i for i in range(1,4)])
for v in [nan,inf,-inf]: add(-5,str(v),I,'avg',[v])
add(-5,'mínimo',N,'var',[1])
add(-5,'media cero',N,'dispersion',[0,0])
mutations=[
 ('entrada',"if s=='ABSENT': continue","if s=='ABSENT': values.append(0); continue",2,'seis estados'),
 ('estadistica','d=len(x)-int(sample)','d=len(x)',9,str(a)),
 ('estadistica','if v==high)','if v==high)[:1]',5,'modes1'),
 ('estadistica',"if method=='Q-EMP':","if False:",4,'P50'),
 ('estadistica','[operator.gt,','[operator.ge,',20,'2'),
 ('estadistica','90*F(sum(n))/d','avg([F(90*i)/F(j) for i,j in pairs])',21,'FD06'),
 ('estadistica','fn(x[i-w:i])','fn(x[::-1][i-w:i])',22,'avg'),
 ('estadistica','return [v for v in x if v<l or v>h]','x[:]=[v for v in x if l<=v<=h]; return []',27,'original'),
 ('entrada','if key in seen: return BAD','if False: return BAD',28,'duplicado'),
 ('entrada','if k not in cat: return BAD\n        c=cat[k]',"if k not in cat: k='OFF-01'\n        c=cat[k]",28,'desconocida')]
scenarios=[(100,20),(500,50),(2000,50),(5000,100)]
oldhash='548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d'
def extra():
    return [('PT-D30','procesos y contenido',True)]+[('EX-D06',str(i+1),True) for i in range(10)]+[('EX-D07','205 y SHA-256',True)]+[('EX-D08',f'RC-{i:02}.{j}',n) for i,(n,m) in enumerate(scenarios,1) for j in (1,2,3)]


blocked={'PT-D17','PT-D18'}
add(17,'FD01 original',sqrt(6)/4,'shape',a,3)
add(18,'FD01 original',F(-3,4),'shape',a,4)

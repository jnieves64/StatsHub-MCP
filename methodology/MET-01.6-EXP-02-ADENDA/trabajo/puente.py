from plan import build
from ensayo import *
def convert(v):
 if isinstance(v,dict):return {k:convert(x) for k,x in v.items()}
 if isinstance(v,list):return [convert(x) for x in v]
 return float(v) if v in ('NaN','Inf') else v
def inputs6(case):
 a=convert(case['input']);obj=a['o'];bs={}
 for i,(k,prod) in enumerate(zip(('P','C','b'),'ADC'),1):
  if a[k.lower()] is None:continue
  values=[a[k.lower()]]+([None] if k=='P' and a.get('partial') else [])
  rs=history(values,first=i,producer=prod)
  for r in rs:
   r.update(var=obj['var'],contract='1.0',season='S',mode='original',unit='TEAM_MATCH',stat=cat[obj['var']]['unidad'])
   if k=='C':r['against']='B'
   if k=='P':r.update(a['rows'])
  bs[k]=dict(rows=rs,frame=[r['id'] for r in rs],mirror=k=='C')
  if k=='P' and a.get('revision'):rs.append(rs[0]|dict(revision=2,value=99)|a['revision'])
 return obj,bs,{k:a[k] for k in ('alpha','minimum')}|dict(cfg={k:v for k,v in a.items() if k not in ('p','c','b','o','rows','revision','alpha','minimum')})
def other(a):return a['o']|dict(team='B',rival='A',home=False)|a.get('other',{})
def before(i,a):
 obj,bs,kw=inputs6(dict(input=a))
 if i==1:return validate(obj)
 if i in (2,3,4):
  r=signal(obj,**bs['P']);return r['value'] if type(r)==dict else r
 if i in (5,8,9,13):
  v=direct(obj,bs,kw['alpha'],kw['minimum'])
  if isinstance(v,str):return v
  return len(v['results']) if i==13 else v['results'][0]['decision'][0]
 if i in (6,7):return convex(a['p'],a['c'],a['alpha'])
 if i in (10,11,12):return fit.coefficient(obj['var'],a['eta'],'synthetic',known,a['e'])
 if i==14:return scenario(dict(enumerate(a['values'])),a['weights'])
 if i==15:return adjust(a['x'],a['tags'],'home',a['factor']) if 'tags' in a else shrink(16,12,0,1)
 if i==16:return transfer(8,a['transfer'],obj)
 if i==18:return subset(a['x'],a['y'])
 return total(obj,other(a),a['x'],a['y'])
if __name__=='__main__':
 cases,_=build()
 refs=['01.emptyteam game season','02.4-2','03.4-0','04.future','05.missing1','06.(0, None, 12)','07.0','07.2','08.0','09.DIS-071','10.eta3','11.OFF-11missing','12.EXP-01','13.1True','14.absent','15.pure','15.(-1, [])','16.bad','17.-18','18.(-2, -3)','19.1','20.league']
 report=['VALID',4,4,I,I,N,N,-1,'EMIT','EMIT',1.5,'EMIT','admitido',3,[13,3],12,'-11/10',10,-8,'OBSERVED',26,26]
 rows={}
 for s,ref in zip(refs,report):
  k='PC-MC'+s;i=int(s[:2]);a=cases[k]['input']
  v=before(i,a)
  rows[k]=dict(auditoria=ref,copia=v,comparador='estado y valor de ruta correspondiente')
 save('baseline.json',rows);print([(k,r['copia']) for k,r in rows.items()])

from puente import *
cases,_=build();out={}
for k in ['06.(0, None, 12)','07.0','07.2','11.OFF-11missing','12.EXP-01','13.1True','01.control','02.4-0','03.4-0','04.original','14.ok','16.ok','19.0']:
 a=cases['PC-MC'+k]['input'];obj,bs,kw=inputs6(dict(input=a))
 if k[:2] in ['06','07']:
  for s in ('P','C','b'):bs.setdefault(s,dict(rows=[],frame=[]))
  v=direct(obj,bs,kw['alpha'],1)
  out[k]=v if type(v)==str else v['results'][1]
 elif k.startswith('11'):out[k]=emit(before(11,a),obj,1,1)
 else:out[k]=before(int(k[:2]),a)
save('baseline_rutas.json',out);print(out)

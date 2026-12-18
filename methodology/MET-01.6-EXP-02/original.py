from pre import *
import types
with zipfile.ZipFile(O/'MET-01.6_evidencias_auditoria.zip') as z:
 for n in ('transporte','colectivo','ajuste','ensayo'):
  mod=types.ModuleType(n);sys.modules[n]=mod
  exec(compile(z.read(n+'.py'),n,'exec'),vars(mod))
from puente import *
cases,_=build()
r={}
for k in ['PC-MC03.4-1','PC-MC03.4-0','PC-MC02.4-3','PC-MC07.2']:
 a=cases[k]['input']
 if k.endswith('07.2'):
  obj,bs,kw=inputs6(dict(input=a))
  bs['P']['rows'][0]['value']=16
  r[k]=[convex(-1,14,1),direct(obj,bs,1,1)['results'][1]]
 else:r[k]=before(int(k[5:7]),a)
save('baseline_extra.json',r);print(r)
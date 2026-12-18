from local import *
assert protect()==readrf('antes.json')
write('despues.json',protect())
write('reproducibilidad.json',{i:sha((E/(i+'.json')).read_bytes()+(E/(i+'reg.json')).read_bytes()) for i in ('P1','P2')})

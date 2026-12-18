"""Fachada de validación y caché. Solo admite entradas sintéticas."""
from motor4 import *
from dataclasses import dataclass
from datetime import date
from series import slope,ac
@dataclass(frozen=True)
class Universe:
 payload:bytes
 fingerprint:str
 @classmethod
 def build(cls,rows,frame,c):
  data=universe(rows,frame,c)
  data['orden']=list(data['data'])
  blob=canon(data)
  return cls(blob,sha(blob))
 def materialize(self,c):
  u=restore(self.fingerprint,self.payload)
  c=config(c)
  validate(u,c)
  # La clave incluye instantánea, revisiones y configuración. No se devuelve el objeto cacheado.
  opts=tuple(sorted((k,freeze(v)) for k,v in c.items()))
  return deepcopy(_cached(self.fingerprint,self.payload,opts))
def freeze(x):
 if isinstance(x,dict):return ('map',tuple(sorted((k,freeze(v)) for k,v in x.items())))
 if isinstance(x,(list,tuple)):return ('seq',tuple(map(freeze,x)))
 return ('atom',type(x).__name__,x)
def thaw(x):
 if x[0]=='map':return {k:thaw(v) for k,v in x[1]}
 if x[0]=='seq':return list(map(thaw,x[1]))
 return x[2]
def restore(fingerprint,payload):
 require(sha(payload)==fingerprint)
 u=json.loads(payload)
 u['data']={i:u['data'][i] for i in u.pop('orden')}
 return u
@lru_cache(64)
def _cached(fingerprint,payload,options):
 u=restore(fingerprint,payload)
 c={k:thaw(v) for k,v in options}
 s=sample(u,c)
 p=integrate(s)
 require(p['estado']==OK,p['estado'])
 return s|dict(perfil=p,universo_id=fingerprint)
def evaluate(rows,frame,c):
 try:return dict(estado=OK,sample=Universe.build(rows,frame,c).materialize(c))
 except (ValueError,KeyError,TypeError,ArithmeticError,IndexError) as ex:
  return dict(estado=str(ex) if str(ex) in (INC,NA,'INCOMPATIBLE') else BAD,motivo=str(ex))

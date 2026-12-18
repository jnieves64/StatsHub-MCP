from custodia import *
H=W/'faseB';R=W/'trabajo'
def put(k,x):
 with (H/k).open('x',encoding='utf8') as stream:stream.write(dump(x))
def read(k):return json.loads((H/k).read_bytes())
def hashes(folder):return {p.relative_to(folder).as_posix():sha(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}
def original():
 protected={p.name:sha(p.read_bytes()) for p in W.iterdir() if p.is_file()}
 assert protected[W.name+'_preedicion.zip']=='9927629a6ba2a7778b22213777b7175595255e6a4a58f01a6687236719de1edb'
 assert protected['preacta_CA-AD01.json']=='d8bf3481bdced40525a10b52676d608b04d39fcd387ce521d2798451311bb10a'
 assert sources()[1]==get('fuentes.json')
 for i,m in get('fuentes.json')['refs'].items():assert hashes(W/i)==m
 assert inventory()==get('antes.json')
 return protected
def loadwork():
 sys.path.insert(0,str(R.resolve()))
 import pre
 pre.W=R
 return pre

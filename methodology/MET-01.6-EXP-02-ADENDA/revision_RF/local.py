from soporte import *
E=W/'revision_RF';L=E/'copia'
def write(k,x):
 with (E/k).open('x',encoding='utf8') as f:f.write(dump(x))
def readrf(k):return json.loads((E/k).read_bytes())
def protect():
 assert original()==read('antesB.json')['faseA']
 return dict(project=inventory(),b=hashes(H),work=hashes(R),a={p.name:sha(p.read_bytes()) for p in W.iterdir() if p.is_file()},refs={k:hashes(W/k) for k in ['uno','dos']})
def boot():
 sys.path.insert(0,str(L.resolve()))
 import pre
 pre.W=L
if __name__=='__main__':
 inv=protect()
 assert inv['b']['acta_CA-AD08.json']=='21a83e94d76166c5e98ab2a68362e09c79b71ed301d4a666f40590b31f9371cd'
 assert inv['b'][W.name+'_evidencias_auditoria.zip']=='baf80da78753c3611b6cfc2d04559bbcdb569753842e1620c94e22c23bd80407'
 write('antes.json',inv)
 L.mkdir()
 for k,h in inv['work'].items():
  if k.startswith('sandbox/') or k in 'pre.py transporte.py colectivo.py ajuste.py ensayo.py plan.py puente.py fixtures.json expectativas.json probar.py'.split():
   q=L/k;q.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(R/k,q)
   assert sha(q.read_bytes())==h
 write('copia.json',hashes(L))
 print(len(inv['project']['files']),len(hashes(L)))

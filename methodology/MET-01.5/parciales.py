from pathlib import Path
import sys,runpy,json,subprocess,hashlib,os
Z=Path(__file__).resolve().parent
if len(sys.argv)>1:
 sys.path.insert(0,os.getcwd())
 class Stop(Exception):pass
 def trace(frame,event,arg):
  if event=='call' and frame.f_code.co_name in ('mutate','mutaciones'):
   ctx=frame.f_back
   rows=ctx.f_globals.get('filas',ctx.f_locals.get('checks',ctx.f_locals.get('results')))
   print(json.dumps(rows,default=str))
   raise Stop
  return None
 sys.settrace(trace)
 script=sys.argv[1];sys.argv=[script,'A']
 try:runpy.run_path(script,run_name='__main__')
 except Stop:pass
 else:raise RuntimeError
else:
 out={}
 for name,script in zip(['2','3','3-EXP-02'],['pruebas.py','bateria.py','pruebas.py']):
  d=Z/'sandbox'/'methodology'/('MET-01.'+name)
  cmd=[sys.executable,'-I','-B','-S','-X','utf8',__file__,script]
  bs=subprocess.check_output(cmd,cwd=d)
  cases=json.loads(bs.splitlines()[-1])
  print(name,len(cases),sum(r.get('resultado',r['estado'])=='PASS' for r in cases))
  out[name]=dict(sha=hashlib.sha256(bs).hexdigest(),cases=cases,command=['python',*cmd[1:6],'parciales.py',script])
 (Z/'parciales.json').write_text(json.dumps(out),encoding='utf8')

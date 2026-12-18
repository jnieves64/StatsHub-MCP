from base4 import *
import subprocess
if len(sys.argv)==1:
 for branch in ['original','corregido']:
  subprocess.run([sys.executable,'-I','-B','-S','-X','utf8',str(X/'lanzar.py'),'contraste.py',branch],check=True)
 got=[r for branch in ['original','corregido'] for r in load(X/('_'+branch)/'diferencias.json')]
 assert [r['racha'] for r in got]==[2,1,2]
 assert [r['peso'] for r in got]==['1/2','1/16','1/2']
 table(X/'contraste_temporal.csv',got)
else:
 version=sys.argv[1]
 sys.path.insert(0,str(X/('_'+version)))
 import motor4 as m
 f=load(X/'fixtures_PC.json')
 rows=[m.obs(i+1,v,f'2026-01-{day:02}T00:00Z',appearance=i,meta={'starter':[flag,f['known']]}) for i,day,v,flag in zip(f['pos'],f['day'],f['values'],f['eligible'])]
 records=[]
 for axis in (['APPEARANCE'] if version=='original' else ['APPEARANCE','ELIGIBLE_APPEARANCE']):
  c=m.cfg(axis=axis,weight=axis,h=1,expr=['starter',True],cut=f['cutoff'],profile='FULL')
  u=m.universe(rows,list('12345'),c)
  s=m.sample(u,c)
  p=m.integrate(s)
  records.append(dict(version=version,eje=axis,racha=s['axis']['rachas'][0],peso=str(s['weights']['raw'][0]),media=str(s['weights']['mean']),acf=p['procedimientos']['ED-08.08']['estado'],config=s['config_id'],muestra=s['sample_id']))
 save(X/('_'+version)/'diferencias.json',records)

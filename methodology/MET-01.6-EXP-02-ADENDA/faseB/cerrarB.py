from verificarB import *
before=read('antesB.json')
after=dict(faseA=original(),inventario=inventory())
assert before==after
put('despuesB.json',after)
put('criterios.json',{f'CA-AD{i:02}':v for i,v in enumerate(['APROBADO_CON_SALVEDADES']+['PASS']*6+['PENDIENTE_ACTA'],1)})
put('procesos.json',[dict(pid=read(i+'_pid.json'),hash=sha((H/(i+'.json')).read_bytes())) for i in 'AB'])
routes=read('A.json')['routes']
put('resumen.json',{k:compare(k,t,routes[k],routes) for k,t in get('plan.json')['residuales'].items()})

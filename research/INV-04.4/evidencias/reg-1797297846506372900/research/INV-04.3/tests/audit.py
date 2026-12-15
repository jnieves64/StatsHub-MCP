import json,sqlite3,base64,os
from contextlib import closing
from plan import sha,canonical
from archive import write

cases={
13:('Componentes conectados','Una respuesta y una versión'),
14:('Dos órdenes y cuatro variaciones','Una identidad equivalente y cuatro distintas'),
15:('TTL 10, edad 5','Un acierto local'),
16:('TTL 10, edad 10 y actualización forzada','Tres envíos'),
17:('Dos por 10 s, tres trabajos','Envíos en 100,100,110'),
18:('Máximo 3, reserva 1','Dos enviados y dos pendientes'),
19:('Nueva ejecución sobre PT-18','Cero envíos adicionales'),
20:('Siete fallos inducidos','Clasificar siete errores y conservar seis cuerpos'),
21:('Máximo 7, dos reintentos, cuatro trabajos','Tres reintentos y última consulta atendida'),
22:('30 trabajos, salida 77','23 confirmados y siete pendientes'),
23:('Reabrir PT-22','Siete envíos, 30 claves distintas'),
24:('Salida 77 dentro de transacción','Rollback y recuperación local sin reenvío'),
25:('Dos procesos, mismo registro','Dos respuestas y una versión'),
26:('Cinco parches con conflicto final','Tres versiones y rechazo de base obsoleta'),
27:('Cuatro parches parciales','Nulo, valor, nulo y extra intacto'),
28:('Proceso Python autónomo','Salida 0 y respuesta íntegra'),
29:('Corte después de recibir el cuerpo','Cuarentena sin reenvío'),
32:('Corte tras aceptación sin respuesta','Incierto sin reenvío ni cuerpo inventado')
}

def audit(folder,n,elapsed,initial=None):
    path=folder/str({19:18,23:22}.get(n,n))
    log={r['id']:r for r in map(json.loads,(folder/'server.jsonl').read_bytes().splitlines())}
    with closing(sqlite3.connect(path/'motor.sqlite')) as db:
        db.row_factory=sqlite3.Row
        assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
        assert not db.execute('pragma foreign_key_check').fetchall()
        tables={t:[dict(x) for x in db.execute('select * from '+t)] for t in
                ['runs','jobs','attempts','checkpoints','versions','consumption']}
        responses={r['attempt']:r for r in db.execute('select * from responses')}
        current=list(db.execute('select * from current_records'))
    jobs=tables['jobs']
    attempts=tables['attempts']
    captures={p.name.split('.')[0] for p in path.glob('*.raw.json')}
    assert captures==set(responses)
    versions=tables['versions']
    actions=[x['action'] for x in tables['checkpoints']]
    byjob={j['id']:j for j in jobs}
    assert len({a['id'] for a in attempts})==len(attempts)
    for a in attempts:
        k=a['id']
        event=log[k]
        spec=json.loads(byjob[a['job']]['spec'])
        assert canonical(event['q']['params']['arguments'])==canonical(spec['args'])
        assert event['q']['params']['name']==spec['tool']
        if k not in responses:
            if n==32:
                assert a['error']=='unknown' and (folder/'accepted.flag').read_text()==k
            else:
                assert a['error']=='timeout' and spec['args']['mode']=='timeout'
            continue
        r=responses[k]
        raw=json.loads((path/(k+'.raw.json')).read_bytes())
        assert r['body']==base64.b64decode(raw['body'])
        assert sha(r['body'])==r['sha']==event['sha']==raw['sha']
        assert event['status']==r['status']==raw['status']
        if r['model']:
            packet=json.loads(r['body'])
            assert packet['id']==event['q']['id']
            assert canonical(packet.get('result',packet.get('error')))==r['model']
            if 'result' in packet:
                assert canonical(packet['result']['structuredContent'])==canonical(spec['args'])
        if not a['error']:
            assert r['model']
    assert all(sha(v['value'].encode())==v['sha'] for v in versions)
    assert len(current)==len({v['entity'] for v in versions})
    codes=[a['error'] for a in attempts]
    times=[a['charged'] for a in attempts]
    assert len(attempts)=={13:1,14:1,15:1,16:3,17:3,18:2,19:2,20:7,21:7,22:23,23:30,24:1,25:2,26:5,27:4,28:1,29:1,32:1}[n]
    if n not in (20,21,26,29,32):
        assert not any(codes)
    if n in (13,28):
        assert len(versions)==len(responses)==1
    if n in (14,15):
        assert jobs[1]['state']=='cached' and jobs[1]['source']==attempts[0]['id']
    if n==16:
        assert times==[100,110,111]
    if n==17:
        assert times==[100,100,110]
    if n in (18,19,22,23):
        assert sum(j['state']=='pending' for j in jobs)=={18:2,19:2,22:7,23:0}[n]
        assert len(actions)==len(attempts)==len(current)
        assert [log[a['id']]['q']['params']['arguments']['id'] for a in attempts]==list(range(len(attempts)))
    if n==20:
        assert codes==['tool','protocol','http_400','http_429','http_503','timeout','invalid']
        assert len(responses)==6
    if n==21:
        assert times==[100,107,114,121,121,122,124]
        assert codes==['http_429']*3+['http_503']*3+[None]
        assert [a['seq'] for a in attempts]==[1,2,3,1,1,2,1]
    if n==24:
        assert len(versions)==len(responses)==len(actions)==1
    if n==25:
        assert len(versions)==1 and len(tables['runs'])==2 and actions==['["new"]','["same"]']
    if n in (26,27):
        assert [json.loads(v['value']) for v in versions]==[
            {'valor':1,'nota':None,'extra':8},{'valor':2,'nota':5,'extra':8},{'valor':2,'nota':None,'extra':8}]
        assert current[0]['rev']==3
        if n==26:
            assert codes==[None]*4+['conflict']
    if n in (29,32):
        assert len(responses)==int(n==29)
        assert codes==['unknown'] and jobs[0]['state']=='uncertain' and not versions
    offset={19:2,23:23}.get(n,0)
    delta=attempts[offset:]
    write(folder/f'snapshot-{n}.json',dict(tables=tables,reader=os.getpid(),initial=initial))
    return dict(prueba={29:'EX-01',32:'EX-02'}.get(n,f'PT-{n}'),estado='APROBADA',inicio=cases[n][0],
                esperado=cases[n][1],obtenido=f'{len(actions)} checkpoints, {len(current)} vigentes, {len(versions)} versiones',
                planificadas=len(jobs)-offset,enviadas=len(delta),
                recibidas=sum(a['id'] in captures for a in delta),
                persistidas=len(responses)-offset,reutilizadas=actions.count('cached'),
                reintentos=sum(a['seq']>1 for a in delta),duplicados=len(current)-len({r['entity'] for r in current}),
                identicos=actions.count('["same"]'),actualizaciones=sum(v['rev']>1 for v in versions),
                errores=','.join(a['error'] for a in delta if a['error']),ms=round(elapsed,3),
                evidencia=f'evidencias/{folder.name}/snapshot-{n}.json')

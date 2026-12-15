import sys,os,json,sqlite3,csv,statistics,base64,math
from pathlib import Path
from collections import Counter,defaultdict
from contextlib import closing
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from timing import stats,virtual
from plan import canonical,sha
from archive import write

def read(p):
    return json.loads(p.read_bytes())

def table(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def analyze(f,n):
    cfg,plan=read(f/'plan.json')
    with closing(sqlite3.connect((f/'motor.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
        db.row_factory=sqlite3.Row
        assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
        assert not db.execute('pragma foreign_key_check').fetchall()
        def rows(t):
            return [dict(r) for r in db.execute('select * from '+t)]
        jobs=rows('jobs')
        attempts=rows('attempts')
        responses=rows('responses')
        current=rows('current_records')
        versions=rows('versions')
        run=rows('runs')[0]
        deadline=rows('deadlines')[0]
        ledger=rows('ledger')
        events=defaultdict(list)
        for e in rows('events'):
            events[e['kind']].append(json.loads(e['info']))
    metrics=[read(p) for p in sorted(f.glob('metrics-*.json'))]
    log=[json.loads(x) for x in (f/'http.jsonl').read_bytes().splitlines()] if (f/'http.jsonl').exists() else []
    network=Counter(x['method'] for x in log)
    calls=[x for x in log if x['method']=='tools/call']
    bykey={x['key']:x for x in calls}
    servers=[read(p) for p in f.glob('server-*.json')]
    xlist=[x for m in metrics for x in m['observations']]
    lat=[(x['end']-x['call'])*1000 for x in xlist if 'call' in x]
    peak=max(s['peak'] for s in servers)
    observed={x['key']:x.get('sleep_ms') for s in servers for x in s['log'] if x['method']=='tools/call'}
    bygroup=defaultdict(list)
    for l in ledger:
        if l['millis'] is not None:
            bygroup[l['group_name']].append(l['millis'])
    s=stats(lat)
    states=Counter(j['state'] for j in jobs)
    ids=[a['id'] for a in attempts]
    pos={j['id']:j['pos'] for j in jobs}
    assert len(ids)==len(set(ids))==len(calls) and set(ids)==set(bykey)
    for a in attempts:
        assert bykey[a['id']]['args']==plan[pos[a['job']]]['args']
    for r in responses:
        k=r['attempt']
        raw=read(f/(k+'.raw.json'))
        assert raw['sha']==r['sha']==sha(r['body'])==bykey[k]['sha']
        assert base64.b64decode(raw['body'])==r['body']
        if r['model']:
            packet=json.loads(r['body'])
            assert packet['id']==bykey[k]['rpc'] and canonical(packet['result'])==r['model']
            assert packet['result']['_meta']['key']==k and packet['result']['structuredContent']==bykey[k]['args']
    for v in versions:
        assert sha(v['value'].encode())==v['sha']
        assert json.loads(v['value'])==bykey[v['attempt']]['args']
    assert all(j['source'] in ids for j in jobs if j['state'] in ('done','cached'))
    bodies=[x for x in calls if (f/(x['key']+'.raw.json')).exists() or (f/'quarantine'/(x['key']+'.raw.json')).exists()]
    assert len(bodies)==len(calls)-(1 if n in (36,50) else 0)
    isolated=list((f/'quarantine').glob('*.raw.json'))
    for p in isolated:
        k=p.name.split('.')[0]
        assert sha(base64.b64decode(read(f/(k+'.witness'))['body']))==bykey[k]['sha']
    missing=len(bodies)-len(responses)-len(isolated)
    assert missing==0 and states['done']==sum(a['state']=='done' for a in attempts)
    assert len(current)==len({v['entity'] for v in versions})
    assert len({v['entity'] for v in current})==len(current)
    end=deadline['end_utc']
    assert end==run['started']+cfg['total'] and all(x[1]==end for x in events['pid'])
    limit=metrics[-1]['limit']
    seconds=cfg['policy']['seconds']
    over=sum(sum(1 for p in ledger[:i+1] if p['stamp']>q['stamp']-seconds)>cfg['policy']['window'] for i,q in enumerate(ledger))
    over+=int(sum(l['cost'] for l in ledger)>limit)
    late=sum(a['charged']>=min(end-cfg['post'],run['started']+cfg['extract'])-cfg['persist']-cfg['close'] for a in attempts)
    late+=sum(m['remaining']<cfg['post'] for m in metrics)
    assert not over and not late
    assert not any(x.get('close_error') for x in xlist)
    assert all(not sv['active'] for sv in servers)
    elapsed=read(f/'wall.json')['ms']
    ms=sum(m['ms'] for m in metrics)
    success=states['done']+states['cached']
    required=sum(p['required'] for p in plan)
    mandatory=sum(plan[j['pos']]['required'] and j['state'] in ('done','cached') for j in jobs)
    assert (run['state']=='complete')==(success==len(plan))
    retries=sum(a['seq']>1 for a in attempts)
    init=network['initialize']
    reasons=[r[1] for r in events['pending']]
    finishkeys=[x['id'] for x in xlist]
    faults=[a['error'] for a in attempts if a['error']]
    assert len(jobs)==len(plan)
    if n in (29,30,31,32,33,34,39,40,43,44,46,48,49):
        assert success==len(plan)
    if n in (29,30):
        assert init==network['tools/list']==network['delete']==(1 if n==29 else 30)
    elif n==31:
        assert init==2 and retries==1 and faults==['session_lost']
    elif n==32:
        assert states['cached']==1 and retries==1 and faults==['http_503'] and len(calls)==2
    elif n in (34,47):
        assert len(set(x[0] for x in events['pid']))==2
        if n==47:
            assert read(f/'first.process.json')['code']==77 and len(ids)==2 and states['pending']==4
    elif n==35:
        assert not calls and 'time' in reasons
    elif n in (36,50):
        assert states['uncertain']==1 and len(ids)==1 and not responses
    elif n==37:
        assert mandatory==required==2 and len(calls)==2
    elif n==38:
        assert [x['args']['i'] for x in calls]==[2,1,0] and 'dependency' in reasons
    elif n==39:
        forecasts=events['forecast']
        assert forecasts[-1]['estimate']<forecasts[0]['estimate'] and max(p['observations'] for p in forecasts)>=3
    elif n==40:
        assert s['p99'] and max(x['args']['ms'] for x in calls)>=120 and len({x['args']['size'] for x in calls})==3
    elif n==41:
        assert len(calls)==2 and set(reasons)=={'window','budget','time'}
    elif n==42:
        from email.utils import parsedate_to_datetime
        assert limit==3 and len(calls)==3 and retries==1
        assert calls[1]['utc']>=parsedate_to_datetime(calls[0]['headers']['Retry-After']).timestamp()
    elif n==43:
        assert peak==cfg['width']
    elif n==44:
        assert finishkeys!=ids and peak==4
    elif n==45:
        assert len(isolated)==len(events['quarantine'])==states['uncertain']==3 and not responses
    elif n==46:
        assert events['enospc']==events['recovered']==ids and len(ids)==1
    elif n==49:
        assert len(current)==1 and [v['rev'] for v in versions]==[1,2]
    def total(k):
        return round(sum(x.get(k,0) for x in xlist),3)
    sleep=sum(x for x in observed.values() if x is not None)
    residual=sum((x['end']-x['call'])*1000-x.get('capture_ms',0)-observed[x['id']]
        for x in xlist if x.get('call') and observed.get(x['id']) is not None)
    write(f/'audit.json',dict(pid=os.getpid(),groups={k:stats(v) for k,v in bygroup.items()},
          forecasts=events['forecast'],pending=events['pending'],states=states,errors=faults,network=network,
          deadline=deadline,attempts=attempts,processes=events['pid'],completed_order=finishkeys))
    return dict(escenario=f.name,semilla=cfg['seed'],sesion='intento' if cfg['once'] else 'reutilizable',
        concurrencia=cfg['width'],pico=peak,plan=len(plan),obligatorias=required,complementarias=len(plan)-required,
        obligatorias_ok=mandatory,enviadas=len(calls),recibidas=len(bodies),persistidas=len(responses),aisladas=len(isolated),
        completadas=success,pendientes=states['pending']+states['retry'],fallidas=states['failed'],inciertas=states['uncertain'],
        locales=states['cached'],reintentos=retries,inicios=init,catalogos=network['tools/list'],cierres=network['delete'],
        reconexiones=sum(max(0,m['opens']-cfg['width']) for m in metrics) if not cfg['once'] else 0,
        http=len(log),real_ms=round(elapsed,3),motor_ms=round(ms,3),virtual_s=None,
        por_min=round(success*60000/elapsed,3),bytes=sum(len(r['body']) for r in responses)+sum(len(base64.b64decode(read(p)['body'])) for p in f.glob('*.witness')),
        persist_ms=total('persist_ms'),cierre_ms=total('close_ms'),init_ms=total('init_ms'),catalogo_ms=total('list_ms'),
        inducido_ms=round(sleep,3),residuo_sdk_http_ms=round(residual,3),margen_s=round(metrics[-1]['remaining'],4),
        max_unidades=limit,excesos_cuota=over,excesos_tiempo=late,duplicados=0,perdidas=missing,
        **{'lat_ms_'+k:round(v,4) if v is not None else None for k,v in {**dict.fromkeys(['n','min','max','media','mediana','sd','p90','p95','p99']),**s}.items()})

def capacity(base):
    windows=[]
    runs=[]
    for minutes in (15,30,45,55):
        trials=[]
        for seed in range(44,49):
            trace,seconds,s=virtual(minutes,seed)
            write(base/f'virtual-{minutes}-{seed}.json',dict(trace=trace,elapsed=seconds,sample=s))
            trials.append((len(trace),seconds,s['p95']))
            runs.append(dict(minutos=minutes,semilla=seed,plan=300,obligatorias=210,complementarias=90,
                completadas=len(trace),pendientes=300-len(trace),duracion_virtual_s=seconds,
                margen_extraccion_s=minutes*60-seconds,por_min_virtual=60*len(trace)/seconds,
                **stats([p['seconds'] for p in trace])))
        counts=[x[0] for x in trials]
        conservative=min(min(counts),math.floor((minutes*60-45)/(1.2*max(x[2] for x in trials))))
        windows.append(dict(extraccion_min=minutes,total_s=3600,post_min=60-minutes,guarda_s=45,
            maxima_simulada=max(counts),minima_simulada=min(counts),mediana=statistics.median(counts),
            conservadora=conservative,obligatorias=210,porcentaje_obligatorias_medio=round(statistics.mean(min(210,c)/2.1 for c in counts),2),
            max_duracion_simulada_s=max(x[1] for x in trials),cuello='cuota' if max(counts)==240 else 'tiempo',
            impedimento='tope 240 de 300' if min(counts)==240 else 'plazo o cuota inferior al plan'))
    table(base/'virtual.csv',runs)
    return windows

def report(base):
    assert read(base/'before.json')==read(base/'after.json')
    crit=read(ROOT/'fixtures/criterios.json')
    reg=read(ROOT/'evidencias/regression.json')
    rows=[]
    for n,count,w,once,seed in read(base/'cases.json'):
        f=base/f'{n}-{w}-{seed}'
        print(f.name,flush=True)
        rows.append(analyze(f,n))
    windows=capacity(base)
    cases=[]
    for n,expected in crit.items():
        selected=[x for x in rows if x['escenario'].startswith(n+'-')]
        assert selected
        if n=='30':
            selected+=[r for r in rows if r['escenario'].startswith('29-')]
            assert len(selected)==4
        if n=='43':
            assert len(selected)==6
        if n=='48':
            assert len(windows)==4
        cases.append(dict(prueba='PT-'+n,criterio=expected,estado='APROBADA',
            escenarios=' '.join(x['escenario'] for x in selected),
            enviadas=sum(x['enviadas'] for x in selected),completadas=sum(x['completadas'] for x in selected),
            pendientes=sum(x['pendientes'] for x in selected),inciertas=sum(x['inciertas'] for x in selected),
            evidencia=' '.join(str((base/x['escenario']/'audit.json').relative_to(ROOT)) for x in selected)))
    assert len(cases)==20
    summary=dict(run=base.name,archivos=len(read(base/'before.json')),regresion=reg,pruebas=cases,
        perfil=read(base/'profile/breakdown.json'),traspaso=read(base/'next-window/proof.json'),
        virtual=list(csv.DictReader((base/'virtual.csv').read_text(encoding='utf-8-sig').splitlines())),
        escenarios=rows,ventanas=windows,lector=os.getpid())
    for folder in [base,ROOT]:
        table(folder/'matriz_pruebas.csv',cases)
        table(folder/'matriz_rendimiento.csv',rows)
        table(folder/'capacidad_operativa.csv',windows)
        write(folder/'resultados.json',summary)
    print(windows)

if __name__=='__main__':
    assert __debug__
    report(Path(sys.argv[1]).resolve())

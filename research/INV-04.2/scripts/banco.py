"""Banco sintético INV-04.2. Ejecutar con -B, sin optimizaciones."""
import asyncio, csv, hashlib, json, os, sqlite3, subprocess, sys, threading, time
from datetime import datetime, timezone
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.metadata import version
from contextlib import closing
import httpx2
from mcp import ClientSession, MCPError
from mcp.types import CallToolResult, PaginatedRequestParams
from mcp.client.streamable_http import streamable_http_client

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / 'fixtures'
if not __debug__:
    raise RuntimeError('Se requieren verificaciones activas')

def now():
    return datetime.now(timezone.utc).isoformat()

def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(',', ':')).encode()

def digest(b):
    return hashlib.sha256(b).hexdigest()

def read(p):
    return json.loads(p.read_bytes())

def save(p, x):
    p.write_text(json.dumps(x, ensure_ascii=False, indent=2), encoding='utf8')

def hashes():
    baseline = read(ROOT.parent/'INV-04.1/resultados.json')['sha256']
    assert len(baseline) == 7
    return {k:digest((ROOT.parents[1]/k).read_bytes()).upper() for k in baseline}

def differences(a,b,path='$'):
    if type(a) is not type(b):
        return [f'{path}: {type(a).__name__} != {type(b).__name__}']
    if isinstance(a,dict):
        return [path+'.'+k+' ausente o extra' for k in sorted(a.keys() ^ b.keys())] + [
            d for k in sorted(a.keys() & b.keys()) for d in differences(a[k],b[k],path+'.'+k)]
    if isinstance(a,list):
        return ([path+' longitud'] if len(a)!=len(b) else []) + [
            d for i,(x,y) in enumerate(zip(a,b)) for d in differences(x,y,f'{path}[{i}]')]
    return [] if a==b else [path+' valor']

def stats(group,i):
    return dict(id=f'SYN-{group}-{i}',sintetico=True,equipo=f'SYN-E{i%2}',
                encuentro=f'SYN-M{i//2}',jugador=f'SYN-J{i}',titular=i%2==0,
                minutos=90 if i%2==0 else 15,remates=i%5,tiros_a_puerta=i%5//2,
                faltas=i%3,pases=10+i,xG=0.125*i,nota=None,
                **({'opcional':0} if i%2==0 else {}))

def result(text='SINTÉTICO', **extra):
    return dict(content=[dict(type='text',text=text)],isError=False,**extra)

def fixtures():
    cases=[]
    def add(n,key,value,tool='muestra',**args):
        cases.append(dict(pt=f'PT-{n:02}',tool=tool,args=dict(caso=key,**args),expected=value))
    add(1,'texto',result('SINTÉTICO inicio\n'+'Partido ficticio. '*30+'FIN'))
    for i in (2,3,4,6):
        data=dict(sintetico=True,registros=[stats(i,j) for j in range(2)])
        if i==4:
            data['liga']={'equipos':[{'id':'SYN-E0','partidos':[{'id':'SYN-M0',
                'goles':2,'pases':311,'jugadores':['SYN-J0']}]}]}
        value=result(structuredContent=data)
        if i==6:
            value['_meta']={'example.org/prueba':{'origen':'sintético','valor':[0,None,True]}}
        add(i,str(i),value)
    add(5,'unicode',result('SINTÉTICO Ñ ⚽ 東京 e\u0301 é " \\ \r\n\tlínea 2\n'))
    add(7,'rechazo',dict(result('SINTÉTICO rechazo'),isError=True))
    add(7,'protocolo',dict(code=-32602,message='SINTÉTICO argumento inválido',data={'caso':7}),'inexistente')
    for size in (10000,100000,1000000):
        base='SINTÉTICO FIN'
        add(8,str(size),result('SINTÉTICO '+'x'*(size-len(canon(result(base))))+'FIN'))
    for j in range(20):
        add(9,f's{j}',result(structuredContent={'registros':[stats(9,j)]}))
    for n in (10,12):
        for j in range(5):
            add(n,'pagina',result(structuredContent=dict(sintetico=True,
                registros=[stats(10,k) for k in range(j*3,j*3+3)],
                siguiente=j+1 if j<4 else None)), 'pagina',pagina=j)
    return sorted(cases,key=lambda x:x['pt'])

def rows(obj):
    return obj.get('structuredContent',{}).get('registros',[])

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def do_GET(self):
        self.send_error(405)

    def do_POST(self):
        if self.path!='/mcp' or self.headers.get('Origin'):
            return self.send_error(403)
        raw=self.rfile.read(int(self.headers['Content-Length']))
        q=json.loads(raw)
        method=q['method']
        p=q.get('params',{})
        key=str(q.get('id','notify'))
        (D/f'{key}.request.json').write_bytes(raw)
        with (D/'server.jsonl').open('ab') as f:
            f.write(canon(dict(utc=now(),request=q))+b'\n')
        if 'id' not in q:
            self.send_response(202)
            self.end_headers()
            return
        kind='result'
        if method=='initialize':
            body=dict(protocolVersion='2025-11-25',capabilities={'tools':{}},
                      serverInfo=dict(name='SINTETICO',version='1'))
        elif method=='tools/list':
            second=p.get('cursor')=='segunda'
            body=dict(tools=[dict(name='pagina' if second else 'muestra',
                      description='SINTÉTICO',inputSchema={'type':'object'})])
            if not second:
                body['nextCursor']='segunda'
        elif method=='tools/call':
            body=next((c['expected'] for c in self.server.cases
                       if c['tool']==p['name'] and c['args']==p['arguments']),None)
            if body is None or 'code' in body:
                kind='error'
                body=body or dict(code=-32602,message='SINTÉTICO inválido')
        else:
            kind,body='error',dict(code=-32601,message='SINTÉTICO desconocido')
        data=json.dumps({'jsonrpc':'2.0','id':q['id'],kind:body},ensure_ascii=False).encode()
        (D/f'{key}.sent.json').write_bytes(data)
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

async def capture(response):
    if response.status_code==200:
        b=await response.aread()
        key=json.loads(b)['id']
        (D/f'{key}.received.json').write_bytes(b)

async def execute(port, cases, db):
    async with httpx2.AsyncClient(trust_env=False,event_hooks={'response':[capture]}) as http:
        async with streamable_http_client(f'http://127.0.0.1:{port}/mcp',http_client=http) as streams:
            async with ClientSession(*streams,read_timeout_seconds=15) as session:
                init=await session.initialize()
                first=await session.list_tools()
                assert first.next_cursor=='segunda'
                last=await session.list_tools(params=PaginatedRequestParams(cursor=first.next_cursor))
                assert [x.name for x in first.tools+last.tools]==['muestra','pagina'] and not last.next_cursor
                save(D/'init.json',init.model_dump(mode='json',by_alias=True,exclude_unset=True))
                page=0
                for i,c in enumerate(cases):
                    args=c['args'].copy()
                    if c['tool']=='pagina':
                        args['pagina']=page
                        assert args==c['args']
                    utc=now()
                    start=time.perf_counter()
                    try:
                        model=await session.call_tool(c['tool'],args)
                        assert isinstance(model,CallToolResult)
                        category='isError' if model.is_error else 'result'
                    except MCPError as exc:
                        category='MCPError'
                        model=exc.error
                    ms=(time.perf_counter()-start)*1000
                    q=json.loads((D/'server.jsonl').read_bytes().splitlines()[-1])['request']
                    key=q['id']
                    assert q['method']=='tools/call' and q['params']['arguments']==args
                    payload=model.model_dump_json(by_alias=True,exclude_unset=True)
                    (D/f'{key}.model.json').write_bytes(payload.encode())
                    obj=json.loads(payload)
                    info=dict(indice=i,rpc=key,utc=utc,ms=ms,categoria=category,
                              modelo=type(model).__name__,campos_sdk=sorted(model.model_fields_set))
                    with db:
                        db.execute('INSERT INTO historial VALUES (?,?,?)',(key,canon(info).decode(),payload))
                        for row in rows(obj):
                            db.execute('INSERT INTO datos VALUES (?,?) ON CONFLICT(id) DO NOTHING',
                                       (row['id'],canon(row).decode()))
                            assert db.execute('SELECT valor FROM datos WHERE id=?',(row['id'],)).fetchone()[0]==canon(row).decode()
                    if c['tool']=='pagina':
                        page=obj['structuredContent']['siguiente']
                        if page is None:
                            page=0

def verify():
    run=read(D/'run.json')
    assert run['pid']!=os.getpid()
    cases=read(FIX/'casos.json')
    assert digest(canon(cases))==run['fixture_sha256']
    log=[json.loads(x) for x in (D/'server.jsonl').read_bytes().splitlines()]
    calls=[x['request'] for x in log if x['request']['method']=='tools/call']
    with closing(sqlite3.connect((D/'datos.sqlite').as_uri()+'?mode=ro',uri=True)) as db:
        assert db.execute('pragma integrity_check').fetchone()==('ok',)
        hist={k:(json.loads(m),v) for k,m,v in db.execute('select * from historial')}
        normalized=dict(db.execute('select * from datos'))
    assert len(hist)==len(calls)==len(cases)==41
    details=[]
    unique={}
    for i,(c,q) in enumerate(zip(cases,calls)):
        k=q['id']
        info,s=hist[k]
        assert info['indice']==i and q['params']['name']==c['tool'] and q['params']['arguments']==c['args']
        a=c['expected']
        sent=(D/f'{k}.sent.json').read_bytes()
        got=(D/f'{k}.received.json').read_bytes()
        raw=(D/f'{k}.model.json').read_bytes()
        b=json.loads(raw)
        envelope=json.loads(sent)
        assert envelope['id']==k
        category='MCPError' if 'code' in a else 'isError' if a['isError'] else 'result'
        diff=differences(a,b)+differences(a,envelope['error' if 'code' in a else 'result'])
        if info['categoria']!=category:
            diff.append('categoría')
        if sent!=got:
            diff.append('cuerpo HTTP')
        for row in rows(a):
            unique[row['id']]=canon(row).decode()
        persisted=sum(normalized.get(r['id'])==canon(r).decode() for r in rows(b))
        disk=s.encode()==raw and persisted==len(rows(b))
        ok=not diff and canon(a)==canon(b) and disk
        details.append(dict(**info,arquitectura='A',ejecucion=D.name,prueba=c['pt'],
            herramienta=c['tool'],argumentos=c['args'],bytes_esperados=len(canon(a)),
            bytes_recibidos=len(canon(b)),bytes_http_emitidos=len(sent),bytes_http_recibidos=len(got),
            bytes_modelo=len(raw),bytes_http_identicos=sent==got,sha256_http=digest(got),
            campos_esperados=list(a),campos_recibidos=list(b),registros_esperados=len(rows(a)),
            registros_recibidos=len(rows(b)),registros_persistidos=persisted,diferencias=diff,
            persistencia=disk,semantica=not differences(a,b),json_normalizado=canon(a)==canon(b),
            sha256=digest(canon(b)),sha256_esperado=digest(canon(a)),estado='APROBADA' if ok else 'FALLO'))
    checks=[]
    for n in range(1,13):
        pt=f'PT-{n:02}'
        subset=[x for x in details if x['prueba']==pt]
        group=details if n==11 else subset
        ok=all(x['estado']=='APROBADA' for x in group) and bool(group)
        if n==11:
            ok=normalized==unique and all(x['persistencia'] for x in group)
        if n==12:
            ok=ok and normalized==unique and len(unique)==43 and [
                x['sha256'] for x in subset]==[x['sha256'] for x in details if x['prueba']=='PT-10']
        checks.append(dict(prueba=pt,estado='APROBADA' if ok else 'FALLO',llamadas=len(subset),
            respuestas_revisadas=len(group),esperados=sum(x['registros_esperados'] for x in group),
            recibidos=sum(x['registros_recibidos'] for x in group),
            persistidos=sum(x['registros_persistidos'] for x in group),
            max_bytes=max(x['bytes_recibidos'] for x in group),
            ms_llamadas=round(sum(x['ms'] for x in subset),3)))
    after=hashes()
    assert after==run['antes']
    ms=sum(x['ms'] for x in details)
    summary=dict(estado='APROBADA' if all(x['estado']=='APROBADA' for x in checks) else 'FALLO',
        llamadas=len(details),semantica=sum(x['semantica'] for x in details),
        canonicos=sum(x['json_normalizado'] for x in details),cuerpos=sum(x['bytes_http_identicos'] for x in details),
        unicos=len(normalized),ms_total_llamadas=ms,ms_media=ms/len(details),
        ms_ejecucion=run['ms_ejecucion'],pid_lector=os.getpid())
    report=dict(arquitectura='A',sintetico=True,ejecucion=D.name,run=run,despues=after,
                resumen=summary,pruebas=checks,consultas=details)
    save(D/'verificacion.json',report)
    save(ROOT/'resultados.json',report)
    with (ROOT/'comparativa.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(checks[0]))
        writer.writeheader()
        writer.writerows(checks)
    print(summary)
    assert summary['estado']=='APROBADA'

def run():
    start=time.perf_counter()
    before=hashes()
    assert before==read(ROOT.parent/'INV-04.1/resultados.json')['sha256']
    D.mkdir(parents=True)
    FIX.mkdir(exist_ok=True)
    path=FIX/'casos.json'
    cases=fixtures()
    if not path.exists():
        save(path,cases)
    assert canon(read(path))==canon(cases)
    runinfo=dict(antes=before,pid=os.getpid(),inicio=now(),fixture_sha256=digest(canon(cases)),
                 python=sys.version,mcp=version('mcp'),httpx2=version('httpx2'),sqlite=sqlite3.sqlite_version)
    save(D/'antes.json',runinfo)
    with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
        server.cases=read(path)
        thread=threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        try:
            with closing(sqlite3.connect(D/'datos.sqlite')) as db:
                db.executescript('CREATE TABLE historial(rpc INTEGER PRIMARY KEY,info TEXT,payload TEXT);'
                                 'CREATE TABLE datos(id TEXT PRIMARY KEY,valor TEXT);')
                asyncio.run(execute(server.server_port,cases,db))
        finally:
            server.shutdown()
            thread.join()
    runinfo.update(fin=now(),ms_ejecucion=(time.perf_counter()-start)*1000)
    save(D/'run.json',runinfo)
    subprocess.run([sys.executable,'-B',__file__,'verificar',D.name],check=True)

if __name__=='__main__':
    if len(sys.argv)==1:
        D=ROOT/'evidencias'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        run()
    else:
        assert sys.argv[1]=='verificar'
        name=sys.argv[2] if len(sys.argv)>2 else read(ROOT/'resultados.json')['ejecucion']
        assert name[:-1].replace('T','').isdigit() and name.endswith('Z')
        D=ROOT/'evidencias'/name
        verify()

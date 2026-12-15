import time,json,threading,uuid
from email.utils import formatdate
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from plan import canonical,sha

class Mock(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_DELETE(self):
        self.handle_rpc('delete')
    def do_GET(self):
        self.handle_rpc('get')
    def do_POST(self):
        if self.headers.get('Origin') or self.path!='/mcp':
            return self.send_error(403)
        q=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        self.handle_rpc(q['method'],q)
    def handle_rpc(self,method,q=None):
        s=self.server
        q=q or {}
        sid=self.headers.get('Mcp-Session-Id')
        key=self.headers.get('X-Key')
        args=q.get('params',{}).get('arguments',{})
        call=method=='tools/call'
        status=200
        extra={}
        started=time.perf_counter()
        with s.lock:
            if method=='initialize':
                sid=uuid.uuid4().hex
                s.sessions.add(sid)
                extra['Mcp-Session-Id']=sid
            if method=='delete':
                s.sessions.discard(sid)
            if call:
                s.active+=1
                s.peak=max(s.peak,s.active)
                s.count+=1
                index=s.count
        packet={'jsonrpc':'2.0','id':q.get('id')}
        if method=='initialize':
            packet['result']=dict(protocolVersion='2025-11-25',capabilities={'tools':{}},serverInfo=dict(name='SYN',version='4'))
        elif method=='tools/list':
            packet['result']={'tools':[{'name':'sample','inputSchema':{'type':'object'}}]}
        elif call:
            mode=args.get('mode')
            if sid not in s.sessions or (mode=='lost' and index==2):
                status=404
                s.sessions.discard(sid)
            elif mode=='quota' and index==1:
                status=429
                extra={'Retry-After':formatdate(int(time.time())+2,usegmt=True),'X-Synthetic-Limit':'3'}
            elif mode=='busy' and index==1:
                status=503
            elif mode=='disconnect':
                status=0
                s.sessions.discard(sid)
            packet['result']={'content':[dict(type='text',text='SYN'+'a'*args['size'])],
                              'structuredContent':args,'isError':False,'_meta':{'key':key}}
        else:
            status={'get':405,'delete':200}.get(method,202)
        data=canonical(packet).encode() if 'id' in q else b''
        if status>=400:
            data=canonical({'synthetic':True,'status':status}).encode()
        entry=dict(method=method,sid=sid,key=key,started=started,utc=time.time(),status=status,
                   args=args,sha=sha(data),headers=extra,rpc=q.get('id'))
        with s.lock:
            s.logs.append(entry)
            with (s.folder/'http.jsonl').open('a',encoding='utf8') as f:
                f.write(canonical(entry)+'\n')
        if call:
            t=time.perf_counter()
            time.sleep(args['ms']/1000)
            with s.lock:
                entry['sleep_ms']=(time.perf_counter()-t)*1000
                s.active-=1
        if not status:
            self.close_connection=True
            return
        try:
            self.send_response(status)
            for k,v in extra.items():
                self.send_header(k,v)
            self.send_header('Content-Type','application/json')
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            pass

def start(folder):
    s=ThreadingHTTPServer(('127.0.0.1',0),Mock)
    s.folder=folder
    s.logs=[]
    s.lock=threading.Lock()
    s.sessions=set()
    s.active=s.count=s.peak=0
    threading.Thread(target=lambda:s.serve_forever(.02),daemon=True).start()
    return s

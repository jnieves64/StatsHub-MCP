import json,time,threading
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from plan import canonical,sha

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_GET(self):
        self.send_error(405)
    def do_POST(self):
        if self.path!='/mcp' or self.headers.get('Origin'):
            return self.send_error(403)
        q=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        if 'id' not in q:
            self.send_response(202)
            self.end_headers()
            return
        p=q.get('params',{})
        packet={'jsonrpc':'2.0','id':q['id']}
        status=200
        mode=None
        if q['method']=='initialize':
            packet['result']=dict(protocolVersion='2025-11-25',capabilities={'tools':{}},serverInfo=dict(name='SYN',version='1'))
        elif q['method']=='tools/list':
            packet['result']={'tools':[dict(name='echo',inputSchema={'type':'object'})]}
        else:
            assert q['method']=='tools/call'
            key=self.headers['X-Correlation']
            args=p['arguments']
            mode=args.get('mode')
            if mode=='protocol':
                packet['error']=dict(code=-32602,message='SYN protocol')
            elif mode=='invalid':
                packet['result']={'content':123}
            elif isinstance(mode,int):
                status=mode
                packet={'synthetic':True,'status':status}
            else:
                packet['result']=dict(content=[dict(type='text',text='Sintético ⚽')],
                     structuredContent=args,isError=mode=='tool',_meta={'synthetic':True})
            data=canonical(packet).encode()
            with (self.server.folder/'server.jsonl').open('a',encoding='utf8') as f:
                f.write(canonical(dict(id=key,q=q,status=status,sha=sha(data),time=time.time()))+'\n')
            if mode=='unanswered':
                (self.server.folder/'accepted.flag').write_text(key)
                time.sleep(3)
                return
            if mode=='timeout':
                time.sleep(2)
                return
        data=canonical(packet).encode()
        self.send_response(status)
        if status==429:
            self.send_header('Retry-After','7')
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)

def start(folder):
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    server.folder=folder
    threading.Thread(target=server.serve_forever,daemon=True).start()
    return server

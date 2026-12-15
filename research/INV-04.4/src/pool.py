import asyncio,time,json,httpx2
from contextlib import AsyncExitStack
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

class Lane:
    def __init__(self,port,archive,once):
        self.port,self.archive,self.once=port,archive,once
        self.q=asyncio.Queue()
        self.task=asyncio.create_task(self.loop())
        self.stack=None
        self.stats=[]
        self.current=None
        self.opens=0

    async def request(self,r):
        if r.method=='POST' and json.loads(r.content)['method']=='tools/call':
            r.headers['X-Key']=self.current['id']

    async def receive(self,r):
        key=r.request.headers.get('X-Key')
        if not key:
            return
        body=await r.aread()
        x=self.current
        if x['id']!=key:
            raise RuntimeError('correlation')
        start=time.perf_counter()
        x['status']=r.status_code
        x['limit']=r.headers.get('X-Synthetic-Limit')
        self.archive.capture(key,r.status_code,body,r.headers)
        x['capture_ms']=(time.perf_counter()-start)*1000

    async def open(self,timeout):
        t=time.perf_counter()
        a=self.stack=AsyncExitStack()
        client=await a.enter_async_context(httpx2.AsyncClient(trust_env=False,timeout=timeout+.25,
            event_hooks={'request':[self.request],'response':[self.receive]}))
        streams=await a.enter_async_context(streamable_http_client(f'http://127.0.0.1:{self.port}/mcp',http_client=client))
        self.session=await a.enter_async_context(ClientSession(*streams,read_timeout_seconds=timeout))
        await self.session.initialize()
        self.opens+=1
        self.current['init_ms']=(time.perf_counter()-t)*1000
        t=time.perf_counter()
        self.tools={tool.name for tool in (await self.session.list_tools()).tools}
        self.current['list_ms']=(time.perf_counter()-t)*1000

    async def close(self):
        if self.stack:
            t=time.perf_counter()
            stack,self.stack=self.stack,None
            try:
                await stack.aclose()
            except BaseExceptionGroup as e:
                net,other=e.split(httpx2.TransportError)
                if net:
                    self.current['transport_error']=repr(net)[:200]
                if other:
                    self.current['close_error']=repr(other)[:200]
            except Exception as e:
                self.current['close_error']=repr(e)[:200]
            self.current['close_ms']=(time.perf_counter()-t)*1000

    async def loop(self):
        while True:
            item=await self.q.get()
            if item is None:
                await self.close()
                return
            key,spec,until,f=item
            self.current=x=dict(id=key,status=None,model=None,error='unknown',start=time.perf_counter())
            self.stats.append(x)
            try:
                if not self.stack:
                    await self.open(max(.01,until-time.perf_counter()))
                if spec['tool'] not in self.tools:
                    raise ValueError('catalog')
                left=until-time.perf_counter()
                if left<=0:
                    x['error']='unsent'
                else:
                    x['call']=time.perf_counter()
                    model=await self.session.call_tool(spec['tool'],spec['args'],read_timeout_seconds=left)
                    x['model']=model.model_dump(mode='json',by_alias=True,exclude_unset=True)
                    x['error']='tool' if model.is_error else None
            except (Exception,asyncio.CancelledError) as exc:
                x['diagnostic']=repr(exc)[:200]
            x['end']=time.perf_counter()
            if x['status'] and x['status']>=400:
                x['error']='http_'+str(x['status'])
            if self.once or x['error']:
                await self.close()
            f.set_result(x)

    async def call(self,key,spec,until):
        f=asyncio.get_running_loop().create_future()
        await self.q.put((key,spec,until,f))
        return await f

    async def stop(self):
        await self.q.put(None)
        await self.task

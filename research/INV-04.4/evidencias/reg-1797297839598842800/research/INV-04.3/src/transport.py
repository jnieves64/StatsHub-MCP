import json, base64, httpx2
from mcp import ClientSession, MCPError
from mcp.client.streamable_http import streamable_http_client
from mcp.types import CallToolResult

class LocalHTTP:
    def __init__(self,port,archive,timeout=5):
        self.url=f'http://127.0.0.1:{int(port)}/mcp'
        self.archive=archive
        self.timeout=timeout

    async def call(self,spec,key):
        result={'error':'transport','model':None}
        async def capture(response):
            request=json.loads(response.request.content)
            if request.get('method')!='tools/call':
                return
            body=await response.aread()
            self.archive.capture(key,response.status_code,body,response.headers)
            if response.status_code!=200:
                result['error']='http_'+str(response.status_code)
            else:
                result['error']='invalid'
        try:
            async with httpx2.AsyncClient(trust_env=False,headers={'X-Correlation':key},
                    timeout=self.timeout,event_hooks={'response':[capture]}) as client:
                async with streamable_http_client(self.url,http_client=client) as streams:
                    async with ClientSession(*streams,read_timeout_seconds=self.timeout) as session:
                        await session.initialize()
                        try:
                            model=await session.call_tool(spec['tool'],spec['args'])
                            if isinstance(model,CallToolResult):
                                result.update(error='tool' if model.is_error else None,
                                    model=model.model_dump(mode='json',by_alias=True,exclude_unset=True))
                        except MCPError as exc:
                            if self.archive.load(key,'raw') and result['error']=='invalid':
                                packet=json.loads(base64.b64decode(self.archive.load(key,'raw')['body']))
                                if 'error' in packet:
                                    result.update(error='protocol',model=exc.error.model_dump(mode='json',exclude_unset=True))
                            elif not self.archive.load(key,'raw'):
                                result['error']='timeout' if 'timed out' in str(exc).lower() else 'transport'
        except Exception as exc:
            if not self.archive.load(key,'raw'):
                result['error']='timeout' if 'timeout' in repr(exc).lower() else 'transport'
            result['exception']=type(exc).__name__
        return result


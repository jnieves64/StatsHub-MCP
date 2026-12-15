"""Separar fronteras temporales sin tocar las mediciones de la batería."""
from scenarios import ROOT,inputs,scenario,write,asyncio,sys,Path,time,json
from pool import Lane
from timing import stats
t=time.perf_counter
request,receive=Lane.request,Lane.receive

async def mark_start(self,req):
    await request(self,req)
    if req.headers.get('X-Key'):
        self.current['http_start']=t()

async def mark_end(self,res):
    if res.request.headers.get('X-Key'):
        await res.aread()
        self.current['http_end']=t()
    await receive(self,res)

def profile(base):
    dest=base/'profile'
    dest.mkdir()
    write(dest/'plan.json',inputs(29,30))
    Lane.request,Lane.receive=mark_start,mark_end
    try:
        asyncio.run(scenario(dest,29))
    finally:
        Lane.request,Lane.receive=request,receive
    m=json.loads(next(dest.glob('metrics-*.json')).read_bytes())
    sv=json.loads((dest/'server-full.json').read_bytes())
    sleep={r['key']:r['sleep_ms'] for r in sv['log'] if r['method']=='tools/call'}
    values=[]
    for x in m['observations']:
        assert not x['error'] and x['model']['_meta']['key']==x['id']
        http=(x['http_end']-x['http_start'])*1000
        outer=(x['end']-x['call'])*1000-http-x['capture_ms']
        values.append(dict(http_ms=http,espera_ms=sleep[x['id']],sdk_exterior_ms=outer,persist_ms=x['persist_ms']))
    assert len(values)==30
    write(dest/'breakdown.json',{k:stats([v[k] for v in values]) for k in values[0]})

if __name__=='__main__':
    profile(Path(sys.argv[1]).resolve())

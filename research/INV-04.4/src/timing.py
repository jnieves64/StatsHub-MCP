import time,statistics,math,random
from plan import canonical

def stats(values):
    v=sorted(values)
    if not v:
        return {'n':0}
    out=dict(n=len(v),min=v[0],max=v[-1],media=statistics.mean(v),
             mediana=statistics.median(v),sd=statistics.stdev(v) if len(v)>1 else None)
    for k in (90,95,99):
        out['p'+str(k)]=v[math.ceil(len(v)*k/100)-1] if len(v)>=100//(100-k) else None
    return out

def estimate(values,prior):
    s=stats(values)
    upper=s.get('p95') or s.get('max',prior)
    return max(prior,upper*1.2)

class UTC:
    def __init__(self,source=time.time,mono=time.perf_counter):
        self.source,self.mono=source,mono
        self.zero=mono()
        self.initial=self.high=source()
    def now(self):
        self.high=max(self.high,self.initial+self.mono()-self.zero,self.source())
        return self.high

class Budget:
    def __init__(self,db,cfg,clock):
        self.db,self.clock=db,clock
        self.cfg=cfg
        started=db.execute('select started from runs').fetchone()[0]
        with db:
            db.execute("insert or ignore into deadlines values('R',?,?,?)",
                       (started+cfg['total'],started,canonical(cfg)))
        _,self.end,last,settings=db.execute('select * from deadlines').fetchone()
        if settings!=canonical(cfg):
            raise ValueError('changed configuration')
        self.rollback=clock.now()<last
        self.stop=min(started+cfg['extract'],self.end-cfg['post'])-cfg['close']-cfg['persist']
        self.retry_limit=started+cfg['retry_until']
    def checkpoint(self):
        self.db.execute('update deadlines set last_utc=max(last_utc,?)',(self.clock.now(),))
    def admission(self,s,policy,limit,attempt):
        now=self.clock.now()
        left=min(self.stop,s['due'],self.retry_limit if attempt else self.stop)-now
        total,recent=self.db.execute('select coalesce(sum(cost),0),count(case when stamp>? then 1 end) from ledger',
                                     (now-policy.seconds,)).fetchone()
        v=[r[0]/1000 for r in self.db.execute('select millis from ledger where group_name=? and millis is not null',(s['group'],))]
        bound=estimate(v,s['seconds'])
        rem=limit-total-policy.reserve
        window=policy.window-recent
        cap=max(0,min(int(left/bound),rem//s['cost'],window))
        reason='clock' if self.rollback else 'time' if left<bound else 'budget' if rem<s['cost'] else 'window' if window<1 else ''
        return dict(left=left,units=rem,window=window,estimate=cap,margin=bound-(statistics.mean(v) if v else s['seconds']),
                    bound=bound,group=s['group'],observations=len(v),reason=reason,close=self.cfg['close'])

def virtual(minutes,seed):
    # Una cola secuencial con reloj de eventos, sin E/S ni espera física.
    rng=random.Random(seed)
    samples=[round(rng.lognormvariate(2.25,.55),3) for _ in range(300)]
    deadline=minutes*60
    stop=deadline-45
    elapsed=0
    starts=[]
    trace=[]
    for index,duration in enumerate(samples):
        if len(starts)>=240:
            break
        if len(starts)>=8:
            elapsed=max(elapsed,starts[-8]+60)
        bound=estimate(samples[:index],20)
        if elapsed+bound>stop:
            break
        starts.append(elapsed)
        trace.append(dict(i=index,start=elapsed,seconds=duration,estimate=bound))
        elapsed+=duration
    assert elapsed<=deadline and all(starts[i]-starts[i-8]>=59.99999 for i in range(8,len(starts)))
    return trace,elapsed,stats(samples)

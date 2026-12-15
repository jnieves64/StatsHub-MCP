import hashlib, json, time, asyncio
from dataclasses import dataclass

def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(',', ':'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def identity(spec):
    return sha(canonical([spec['provider'],spec['tool'],spec['args'],spec.get('context',{})]).encode())

@dataclass(frozen=True)
class Policy:
    maximum:int=100
    window:int=100
    seconds:float=60
    reserve:int=0
    retries:int=0
    deadline:float=3600

    def allows(self, db, now, retry, pending):
        used, recent = db.execute('SELECT count(*),count(case when charged>? then 1 end) FROM attempts',
                                  (now-self.seconds,)).fetchone()
        hold = self.reserve + (pending if retry else 0)
        return used+hold < self.maximum and recent+self.reserve < self.window

class Clock:
    now=staticmethod(time.time)
    sleep=staticmethod(asyncio.sleep)

def schedule(db, name, specs, policy, now):
    config=canonical(vars(policy))
    with db:
        db.execute("INSERT OR IGNORE INTO runs VALUES(?,?,?,'active')",(name,now,config))
        if db.execute('SELECT policy FROM runs WHERE id=?',(name,)).fetchone()[0]!=config:
            raise ValueError('policy changed')
        for n,s in enumerate(specs):
            db.execute('INSERT OR IGNORE INTO jobs(id,run,pos,fingerprint,spec) VALUES(?,?,?,?,?)',
                       (f'{name}:{n}',name,n,identity(s),canonical(s)))
        if [r[0] for r in db.execute('SELECT spec FROM jobs WHERE run=? ORDER BY pos',(name,))]!=list(map(canonical,specs)):
            raise ValueError('plan changed')

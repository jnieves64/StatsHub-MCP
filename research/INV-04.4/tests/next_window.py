from scenarios import ROOT,scenario,asyncio,time,write
from carry import pending
import sqlite3,sys,json
from contextlib import closing
from pathlib import Path

def carry(base):
    source=base/'47-2-44'
    dest=base/'next-window'
    dest.mkdir()
    cfg,_=json.loads((source/'plan.json').read_bytes())
    specs=pending(source/'motor.sqlite',time.time()+cfg['total'])
    assert [s['id'] for s in specs]==['2','3','4','5']
    write(dest/'plan.json',[cfg,specs])
    asyncio.run(scenario(dest,51))
    with closing(sqlite3.connect(dest/'motor.sqlite')) as db:
        assert db.execute("select count(*) from jobs where state='done'").fetchone()[0]==4
        assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
    sent=[json.loads(line)['args']['i'] for d in (source,dest)
          for line in (d/'http.jsonl').read_bytes().splitlines() if json.loads(line)['method']=='tools/call']
    assert sorted(sent)==list(range(6))
    assert not pending(base/'36-1-44'/'motor.sqlite',time.time()+20)
    write(dest/'proof.json',dict(ids=sent,uncertain_excluded=True))

if __name__=='__main__':
    carry(Path(sys.argv[1]).resolve())

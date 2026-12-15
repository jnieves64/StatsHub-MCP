"""Traspaso explícito a una ejecución nueva. No altera la base de origen."""
import json,sqlite3
from contextlib import closing

def pending(source,new_due):
    with closing(sqlite3.connect(source.resolve().as_uri()+'?mode=ro',uri=True)) as db:
        data=db.execute('select id,spec,state from jobs order by pos').fetchall()
    done={json.loads(spec)['id'] for _,spec,state in data if state in ('done','cached')}
    result=[]
    for jid,spec,state in data:
        if state!='pending':
            continue
        s=json.loads(spec)
        s.update(origin=jid,due=new_due,deps=[k for k in s['deps'] if k not in done])
        result.append(s)
    return result

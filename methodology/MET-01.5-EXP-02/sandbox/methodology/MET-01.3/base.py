import csv,json,hashlib,os,sys
from pathlib import Path
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parent
EXPERIMENT=ROOT.parent if ROOT.name.startswith('repeticion_') else ROOT
OLD=EXPERIMENT.parent/'MET-01.2'
def canon(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'),default=lambda v:str(v) if isinstance(v,F) else vars(v))
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def save(p,x): Path(p).write_text(canon(x),encoding='utf8')
def table(p,rows):
    with open(p,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        for row in rows:
            w.writerow({k:canon(v) if isinstance(v,(dict,list,tuple)) else v for k,v in row.items()})
def inventory():
    repo=EXPERIMENT.parent.parent
    def fail(e): raise e
    result={}
    for d,dirs,files in os.walk(repo,onerror=fail):
        if Path(d)==EXPERIMENT:
            dirs.clear()
            continue
        for name in files:
            p=Path(d)/name
            with p.open('rb') as f:
                result[p.relative_to(repo).as_posix()]=hashlib.file_digest(f,'sha256').hexdigest()
    return result
if __name__=='__main__':
    assert not Path('antes.json').exists()
    i=inventory()
    save('antes.json',i)
    print(len(i))



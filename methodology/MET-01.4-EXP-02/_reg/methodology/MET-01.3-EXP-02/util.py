from pathlib import Path
import json,csv,hashlib,sys,os,time
from fractions import Fraction as F
root=Path(__file__).resolve().parent
base=root if root.name=='MET-01.3-EXP-02' else root.parent
old=base.parent/'MET-01.3'
prior=base.parent/'MET-01.2'
def canon(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False,default=lambda y:str(y) if type(y)==F else vars(y)).encode()
def sha(data):return hashlib.sha256(data).hexdigest()
def load(path):return json.loads(Path(path).read_bytes())
def save(path,x):Path(path).write_bytes(canon(x))
def table(path,rows):
    with open(path,'w',encoding='utf-8-sig',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:writer.writerow({k:canon(v).decode() if isinstance(v,(list,dict,tuple)) else v for k,v in row.items()})
def readcsv(path):
    with open(path,encoding='utf-8-sig') as stream:return list(csv.DictReader(stream))
def inventory():
    repo=base.parent.parent
    files={}
    denied=[]
    def error(e):
        if Path(e.filename)!=old/'tmpva8h63pl' or not isinstance(e,PermissionError):raise e
        denied.append(str(e.filename))
    for d,dirs,names in os.walk(repo,onerror=error):
        if Path(d)==base:
            dirs.clear()
            continue
        for name in names:
            p=Path(d)/name
            with p.open('rb') as stream:files[p.relative_to(repo).as_posix()]=hashlib.file_digest(stream,'sha256').hexdigest()
    return dict(archivos=files,comprobacion_separada=denied)
if __name__=='__main__':
    dest=sys.argv[1]+'.json'
    assert not Path(dest).exists()
    data=inventory()
    save(dest,data)
    print(len(data['archivos']),data['comprobacion_separada'])


import base64, json, os
from plan import canonical, sha

def write(path,obj):
    temp=path.with_suffix('.tmp')
    with temp.open('wb') as f:
        f.write(canonical(obj).encode())
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp,path)

class Archive:
    def __init__(self,folder):
        self.folder=folder

    def capture(self,key,status,body,headers):
        data=dict(id=key,status=status,body=base64.b64encode(body).decode(),sha=sha(body),
                  retry_after=headers.get('retry-after'))
        write(self.folder/(key+'.raw.json'),data)
        return data

    def stage(self,key,outcome):
        write(self.folder/(key+'.ready.json'),outcome)

    def load(self,key,suffix):
        path=self.folder/(key+'.'+suffix+'.json')
        return json.loads(path.read_bytes()) if path.exists() else None

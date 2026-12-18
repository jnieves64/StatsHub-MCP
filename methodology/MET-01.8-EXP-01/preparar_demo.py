from pathlib import Path
import json
from copy import deepcopy
W=Path(__file__).resolve().parent
a=json.loads((W/'demo/demo_entrada.json').read_bytes())[0]
o=a['objective'];t=a['context']['reference'];co={k:v for k,v in o.items() if k not in ('player','role','regime')};co.update(unit='TEAM_MATCH',available=t['available'],scale='equipo-encuentro')
def proof(**kwargs):return dict(source='synthetic',revision=1,available=t['available'],**kwargs)
def request(o,s,model,**kw):
 return dict(objective=o,source=s,candidate=proof(model=model,hypothesis=True,**kw),policy={'synthetic':True},queries=[dict(op='pmf',k=0),dict(op='pmf',k=2),dict(op='range',a=1,b=3),dict(op='range',a=4,b=8)])
cm=proof(kind='CM',model_id='CM-02',input=dict(o=co,branches=t['branches'],alpha=t['alpha'],minimum=1))
mi=proof(kind='MI',field='scenario',input=a)
parts=[proof(id='S',z='S',weight='3/5',mean=3,model='MP-01',hypothesis=True),proof(id='B',z='B',weight='3/10',mean='3/10',model='MP-01',hypothesis=True),proof(id='U',z='U',weight='1/10')]
rows=[proof(id='E1',x=14,w=1),proof(id='E2',x=16,w=1)]
requests=[request(co,cm,'MP-01'),request(co,cm,'MP-02',r=5),request(co,cm,'MP-03',fixed=True,n=30,p='1/2'),request(co,cm,'MP-04',rows=rows),request(o,mi,'MP-05',parts=parts,exclusive=True,complete=True,structural=True),request(o,mi,'MP-01'),request(co,cm,'MP-02')]
(W/'demo/entrada_probabilistica.json').write_text(json.dumps(requests,sort_keys=True,indent=2),encoding='utf8')

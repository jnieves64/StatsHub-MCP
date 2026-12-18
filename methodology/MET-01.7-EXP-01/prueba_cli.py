from previo import *
import subprocess
raw=subprocess.check_output([sys.executable,'-I','-B','-S','-X','utf8',str(J/'demo.py'),str(J/'demo_entrada.json')])
v=json.loads(raw)
assert len(v)==2 and v==[read('P1.json')['FI-14.'+str(i)] for i in range(2)]
assert v[0]['results']['contribution']['value']=='3' and v[1]['results']['contribution']['decision']=='ABSTAIN'
with (J/'demo_salida.json').open('xb') as f:f.write(raw)
print(len(raw))

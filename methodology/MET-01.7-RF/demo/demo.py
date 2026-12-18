"""Uso local: python -B demo.py [entrada.json]. Emite un único JSON por stdout."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from individual import Facade
def main():
 p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('demo_entrada.json')
 rows=json.loads(p.read_bytes());engine=Facade()
 out=[engine.estimate(**q) for q in rows]
 sys.stdout.buffer.write((json.dumps(out,allow_nan=False,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf8'))
if __name__=='__main__':main()

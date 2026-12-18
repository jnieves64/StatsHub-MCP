from pathlib import Path
import json,sys
from probabilistico import Facade
def main():
 path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('entrada_probabilistica.json')
 inputs=json.loads(path.read_bytes())
 api=Facade()
 print(json.dumps([api.evaluate(**args) for args in inputs],sort_keys=True,ensure_ascii=True))
if __name__=='__main__':main()

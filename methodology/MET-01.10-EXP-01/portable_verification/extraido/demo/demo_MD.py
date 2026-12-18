from pathlib import Path
import json,sys
from dependencia import Facade
def main():
 p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('entrada_MD_final.json')
 f=Facade();print(json.dumps([f.evaluate(**q) for q in json.loads(p.read_bytes())],sort_keys=True,ensure_ascii=True))
if __name__=='__main__':main()

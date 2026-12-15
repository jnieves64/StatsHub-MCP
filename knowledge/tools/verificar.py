from pathlib import Path
import json,hashlib,sys
root=Path(__file__).resolve().parents[1]
m=json.loads((root/'manifest.json').read_text(encoding='utf-8'))
expected={r['path']:r for r in m['files']}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}-{'manifest.json'}
errors=list(actual^set(expected))
for n,r in expected.items():
 p=root/n
 if not p.is_file() or p.is_symlink() or p.stat().st_size!=r['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']: errors.append(n)
print(json.dumps({'status':'FAIL' if errors else 'PASS','files':len(expected),'errors':errors},ensure_ascii=False))
sys.exit(bool(errors))

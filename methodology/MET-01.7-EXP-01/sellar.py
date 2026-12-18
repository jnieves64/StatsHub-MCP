from previo import *
assert not (J/'individual.py').exists()
put('sello.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),hashes={p.name:sha(p.read_bytes()) for p in J.iterdir() if p.is_file()}))

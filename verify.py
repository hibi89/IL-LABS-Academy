from pathlib import Path as P
import zipfile
seen=set()
for z in sorted(P('releases').glob('*.zip')):
 with zipfile.ZipFile(z) as f:
  assert not f.testzip()
  for n in f.namelist():
   if n.endswith('/'):continue
   p=P('v2')/n
   assert p not in seen and p.read_bytes()==f.read(n),p
   seen.add(p)
assert seen=={p for p in P('v2').rglob('*') if p.is_file() and '__pycache__' not in p.parts},seen.symmetric_difference({p for p in P('v2').rglob('*') if p.is_file()})
assert P('releases/IL_LABS_Teaching_Guide_v2.pdf').read_bytes()==P('v2/Instructor/Teaching_Guide.pdf').read_bytes()
print(len(seen),'files match, guide matches')

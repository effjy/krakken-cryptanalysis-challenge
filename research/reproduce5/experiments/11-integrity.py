from pathlib import Path
from collections import Counter
import hashlib,re
L=Path('logs/11')
E=Path('evidence')
for line in Path('logs/11-baseline').read_text().splitlines():
 h,path=line.split('  ',1)
 assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h,path
print('baseline files',len(Path('logs/11-baseline').read_text().splitlines()))
for f in 'check 03-ranks 03-review 04-prefix 04-audit 05-cover 05-fibers 05-replay 07-replay 07-distance 08-math 09 10'.split():
 assert (L/f).read_bytes()==(E/(f+'.txt')).read_bytes(),f
print('13 byte-identical replay outputs plus nested 06 comparisons')
lines=(L/'02-final').read_text().splitlines()
assert lines[:-1]==(E/'02-final.txt').read_text().splitlines()
assert lines[-1]==(E/'02-colour.txt').read_text().splitlines()[-1]
print('02 split records agree')
pattern=r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])'
hashes=set()
for f in E.glob('*.txt'):
 if not f.name.startswith('11-'):hashes.update(re.findall(pattern,f.read_text()))
text='\n'.join(f.read_text() for f in L.iterdir() if f.is_file())
for h in sorted(hashes):
 if h not in text:
  assert h in (E/'06-caps.txt').read_text() and '06-caps identical' in text
 print(h,'confirmed')
print('distinct prior evidence hash strings',len(hashes))
rows=[l.split('|') for l in Path('VERIFICATION_REGISTER.md').read_text().splitlines() if l.startswith('|G')]
ids=[f'G{i:02}-{j+1:02}' for i,n in enumerate([5,5,3,6,4,7,5,6,5,4],1) for j in range(n)]
assert [r[1] for r in rows]==ids
print('register',len(rows),Counter(c for r in rows for c in r[3].split()))
print('origins',Counter(r[2] for r in rows))

import json, numpy as np
from pathlib import Path
x=np.fromfile('actual.bin',np.uint8).reshape(8,4608,3,256)
y=np.fromfile('clang.bin',np.uint8).reshape(8,64,3,256)
assert np.array_equal(x[:,:64],y)
r=json.load(open('results.json'))['results'];lines=Path('rank.log').read_text().splitlines();assert len(lines)==16
for l in lines:
 t,d,*v=l.split();p=r[t.split('.')[0]][int(d)-1];assert list(map(int,v))==[s['rank'] for s in p['stages']]+[p['joint_capacity_rank']];assert p['queries']==13824 and p['flags']==0
assert '105 padding/squeeze boundary cases passed' in Path('boundary.log').read_text()
print('PASS: 64 ranks, 1536 Clang states, transcript counts, primary test flags and boundary log')

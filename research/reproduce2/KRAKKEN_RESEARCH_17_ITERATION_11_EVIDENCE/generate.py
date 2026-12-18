import os,json,sys
from pathlib import Path
import numpy as np
N=16384
rng=np.random.default_rng(int.from_bytes(os.urandom(32),'little'))
def draw(n,h):
 if h:return np.concatenate([np.frombuffer(os.urandom(n*159),np.uint8).reshape(n,159),np.full((n,1),0x86,np.uint8),np.zeros((n,96),np.uint8)],axis=1)
 return np.frombuffer(os.urandom(n*256),np.uint8).reshape(n,256)
def check(b,d,seen):
 for v in (b,b^d):
  for x in v:
   t=x.tobytes();assert t not in seen;seen.add(t)
if sys.argv[1]=='train':
 ds=[Path('control_delta.bin').read_bytes(),Path('family18_delta.bin').read_bytes()+bytes(97)];labels=['historical DL control','H159 family18 unconditioned'];hs=[False,True]
 for i in range(16):
  j=i*1272//16;ds.append((1<<j).to_bytes(256,'little'));labels.append(f'H159 unit bit {j}');hs.append(True)
 for i in range(3):
  a,b=map(int,rng.choice(2048,2,replace=False));ds.append(((1<<a)|(1<<b)).to_bytes(256,'little'));labels.append(f'unrestricted pair bits {a},{b}');hs.append(False)
 for i in range(3):ds.append(os.urandom(256));labels.append(f'unrestricted dense {i}');hs.append(False)
 assert len(set(ds))==24 and all(any(d) for d in ds);Path('directions.bin').write_bytes(b''.join(ds));Path('directions.json').write_text(json.dumps(dict(labels=labels,h159=hs),indent=2))
 seen=set()
 with open('train_bases.bin','wb') as f:
  for d,h in zip(ds,hs):
   a=draw(512,h);check(a,np.frombuffer(d,np.uint8),seen);f.write(a.tobytes())
 Path('ideal_train.bin').write_bytes(os.urandom(24*512*8*256));print('training distinct states',len(seen))
else:
 ds=np.fromfile('directions.bin',np.uint8).reshape(24,256);hs=json.loads(Path('directions.json').read_text())['h159'];seen=set();a=np.fromfile('train_bases.bin',np.uint8).reshape(24,512,256)
 for b,d in zip(a,ds):check(b,d,seen)
 winners=json.loads(Path('winners.json').read_text())
 for j,w in enumerate(winners['actual']):
  k=w['direction'];b=draw(N,hs[k]);check(b,ds[k],seen);Path(f'valid_base_{j:02}.bin').write_bytes(b.tobytes())
 for j,w in enumerate(winners['ideal']):Path(f'ideal_valid_{j:02}.bin').write_bytes(os.urandom(N))
 print('all actual distinct query states',len(seen))

import numpy as np, json, os, sys
from pathlib import Path
from scipy.stats import binomtest
N=65536; K=24; eps=float(np.sqrt(2*np.log(2*K/.01)/N)); win=[int(x) for x in Path('winners.txt').read_text().split()]
if not Path('ideal_valid.bin').exists():
 # Sample each distinct involved coordinate exactly once per trial, preserve overlapping mask dependencies.
 out=np.zeros((N,8),np.uint8)
 for r,w in enumerate(win):
  coords=sorted(set([210,11,1419,1630,w])); raw=np.frombuffer(os.urandom(N),np.uint8); m={c:(raw>>j)&1 for j,c in enumerate(coords)}
  out[:,r]=m[210]|((m[11]^m[1419]^m[1630])<<1)|(m[w]<<2)
 Path('ideal_valid.bin').write_bytes(out.tobytes())
res={}
for name,path in [('actual','valid.bin'),('ideal','ideal_valid.bin')]:
 a=np.fromfile(path,np.uint8).reshape(N,8); assert (a<8).all(); rows=[]
 for r in range(8):
  for j,mask in enumerate([[210],[11,1419,1630],[win[r]]]):
   one=int(((a[:,r]>>j)&1).sum()); corr=1-2*one/N; p=binomtest(one,N,.5).pvalue
   rows.append(dict(round=r+1,test=j,mask=mask,ones=one,correlation=corr,p=float(p),adjusted_p=min(1.,p*K),interval=[max(-1.,corr-eps),min(1.,corr+eps)],abs_ceiling=min(1.,abs(corr)+eps)))
 res[name]=rows
Path('valid_results.json').write_text(json.dumps(dict(N=N,tests=K,epsilon=eps,**res),indent=2))
for r in range(8):
 t=res['actual'][3*r:3*r+3]; u=res['ideal'][3*r:3*r+3]; print(r+1,win[r],*[f'{x["correlation"]:+.7f}' for x in t],f'minp={min(x["adjusted_p"] for x in t):.5g}',*[f'{x["correlation"]:+.7f}' for x in u])
print('epsilon',eps)

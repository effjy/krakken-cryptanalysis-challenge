import numpy as np, json
from pathlib import Path as P
from scipy.stats import binom
N=4096; B=2048; cutoff=.01/(2*8*B)
mask,val=[int.from_bytes(P('mask.bin').read_bytes()[i:i+256],'little') for i in (0,256)]
act=np.fromfile('activity.bin',dtype='<u2').reshape(2,N,8)
assert np.all(act[1,:,0]==5)
def rank(rows,low=False):
 basis={}
 for raw in rows:
  v=int.from_bytes(raw,'little')|(1<<B)
  while v:
   k=(v&-v).bit_length()-1 if low else v.bit_length()-1
   if k not in basis:basis[k]=v;break
   v^=basis[k]
  if len(basis)==B+1:break
 return len(basis)
results={}
for name in ['defects','ideal']:
 data=np.fromfile(name+'.bin',dtype=np.uint8).reshape(2,N,8,256); panels=[]
 for p in range(2):
  rr=[]
  for r in range(8):
   a=np.ascontiguousarray(data[p,:,r,:]);bits=np.unpackbits(a,axis=1,bitorder='little');cnt=bits.sum(axis=0);pv=np.minimum(1,2*binom.cdf(np.minimum(cnt,N-cnt),N,.5));ra=rank(a);rb=rank(a,True);assert ra==rb
   rec=dict(round=r+1,rank=ra,flags=int((pv<cutoff).sum()),min_p=float(pv.min()),max_abs_bias=float(np.max(np.abs(cnt.astype(float)/N-.5))),mean_weight=float(bits.sum(axis=1).mean()),constant_coordinates=int(((cnt==0)|(cnt==N)).sum()),mask_hits=sum((int.from_bytes(x,'little')&mask)==val for x in a),distinct_full=len(set(map(bytes,a))),distinct_prefix64=len(set(map(bytes,a[:,:8]))))
   if name=='defects':rec.update(activity_min=int(act[p,:,r].min()),activity_max=int(act[p,:,r].max()),activity_mean=float(act[p,:,r].mean()))
   rr.append(rec);print(name,p,r+1,rec,flush=True)
  panels.append(rr)
 results[name]=panels
assert results['defects'][1][0]['mask_hits']==N
P('results.json').write_text(json.dumps(dict(n=N,cutoff=cutoff,panels=results),indent=2)+'\n')

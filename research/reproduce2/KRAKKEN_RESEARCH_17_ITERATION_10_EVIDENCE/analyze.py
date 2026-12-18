from pathlib import Path
import numpy as np
from scipy.stats import binom
from collections import Counter
import json
N=2304;Q=2*N;threshold=.01/(8*(3*2050+1))
def rank(rows):
 p={}
 for row in rows:
  x=int.from_bytes(row.tobytes(),'little')|(1<<(row.size*8))
  while x:
   k=x.bit_length()-1
   if k in p:x^=p[k]
   else:p[k]=x;break
 return len(p)
def pv(k,n,p):return np.minimum(1,2*np.minimum(binom.cdf(k,n,p),binom.sf(np.asarray(k)-1,n,p)))
def collisions(a):return sum(k*(k-1)//2 for k in Counter(map(bytes,a)).values())
def xor(a,b):return bytes(x^y for x,y in zip(a,b))
b=Path('bases.bin').read_bytes();pad=bytes([6])+bytes(158)+bytes([128])+bytes(96)
res={}
for tag in ['actual','ideal']:
 data=np.fromfile(tag+'.bin',dtype=np.uint8).reshape(8,Q,3,256);pan=[]
 for r,a in enumerate(data):
  mp={};inv={}
  for i,(s,t,u) in enumerate(a):
   for x,y in [(b[160*i:160*i+160]+bytes(96),bytes(s)),(bytes(160)+bytes(s[160:]),bytes(t)),(xor(t,pad),bytes(u))]:
    assert x not in mp or mp[x]==y
    assert y not in inv or inv[y]==x
    mp[x]=y;inv[y]=x
  d=a[::2]^a[1::2];st=[]
  for j in range(3):
   bits=np.unpackbits(d[:,j],axis=1);counts=bits.sum(axis=0);eq=int((d[:,j,0]==0).sum());p=np.r_[pv(counts,N,.5),pv(int(counts.sum()),N*2048,.5),pv(eq,N,1/256)]
   st.append(dict(rank=rank(d[:,j]),mean_weight=float(counts.sum()/N),flags=int((p<threshold).sum()),min_p=float(p.min()),pair8_eq=eq,zero_diff=int((d[:,j]==0).all(axis=1).sum()),capacity_collisions=collisions(a[:,j,160:]),coord_counts=counts.tolist(),max_bias=float(np.max(np.abs(counts/N-.5)))))
  joint=rank(np.concatenate([d[:,0,160:],d[:,1,160:]],axis=1));target=int((a[:,2,0]==0).sum());tp=float(pv(target,Q,1/256));rec=dict(depth=r+1,queries=len(mp),stages=st,joint_capacity_rank=joint,final_target8=target,target_p=tp,final_collision={str(k*8):collisions(a[:,2,:k]) for k in [2,4,32]},flags=sum(s['flags'] for s in st)+int(tp<threshold));pan.append(rec)
  print(tag,r+1,'rank',[s['rank'] for s in st], 'joint',joint,'flags',rec['flags'],'weight',[round(s['mean_weight'],3) for s in st],'pair8',[s['pair8_eq'] for s in st], 'target',target,'coll',rec['final_collision'],'capacity coll',[s['capacity_collisions'] for s in st],flush=True)
 res[tag]=pan
Path('results.json').write_text(json.dumps({'threshold':threshold,'results':res},indent=2)+'\n')

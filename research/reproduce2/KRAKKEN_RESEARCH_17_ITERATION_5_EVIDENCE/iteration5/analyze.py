import os,json,struct
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
N=2304; T=1024; W=256
read=lambda name:Path(name).read_bytes()
alpha,beta=[int.from_bytes(read('masks.bin')[i:i+W],'little') for i in (0,W)]
bases=[int.from_bytes(read('bases.bin')[i:i+W],'little') for i in range(0,N*W,W)]
assert len(set(bases+[x^alpha for x in bases]))==2*N

def rank(v,reverse=False):
 p={}
 for x in v:
  x|=1<<2048
  while x:
   k=(x&-x).bit_length()-1 if reverse else x.bit_length()-1
   if k not in p:p[k]=x;break
   x^=p[k]
 return len(p)
def stats(rows):
 flags=[f for f,d in rows]; v=[d for f,d in rows]; assert all(bool(f&1)==(d==0) for f,d in rows); assert all(not (f&2) or f&1 for f in flags)
 k=sum(d&1 for d in v); r=rank(v);assert rank(v,True)==r
 return dict(closures=sum(f==1 for f in flags),swaps=sum(bool(f&2) for f in flags),rank=r,bit0=k,p=binomtest(k,len(v)).pvalue,mean_weight=sum(d.bit_count() for d in v)/len(v))
def rowread(b):return [(b[i],int.from_bytes(b[i+1:i+257],'little')) for i in range(0,len(b),257)]
a=rowread(read('boom.bin')); assert len(a)==8*N
# exact lazy maps. Record each returned pair in order, including repeated entries.
def ideal():
 with open('ideal_transcript.bin','wb') as tr,open('ideal_boom.bin','wb') as f:
  for r in range(8):
   p={};inv={}
   def draw(used):
    while True:
     x=int.from_bytes(os.urandom(W),'little')
     if x not in used:return x
   def record(x,y):tr.write(x.to_bytes(W,'little')+y.to_bytes(W,'little'))
   def fw(x):
    if x not in p:
     y=draw(inv);p[x]=y;inv[y]=x
    y=p[x];record(x,y);return y
   def bw(y):
    if y not in inv:
     x=draw(p);p[x]=y;inv[y]=x
    x=inv[y];record(x,y);return x
   for x in bases:
    y=fw(x);z=fw(x^alpha);u=bw(y^beta);v=bw(z^beta);d=u^v^alpha;flag=int(d==0)|2*int(y==z^beta);f.write(bytes([flag])+d.to_bytes(W,'little'))
if not Path('ideal_transcript.bin').exists():ideal()
# Verify archived reference transcript and queries; independent of generation.
with open('ideal_transcript.bin','rb') as f:
 ir=[]
 for r in range(8):
  p={};inv={}
  for x in bases:
   pairs=[]
   for _ in range(4):
    u=int.from_bytes(f.read(W),'little');v=int.from_bytes(f.read(W),'little');assert p.get(u,v)==v and inv.get(v,u)==u;p[u]=v;inv[v]=u;pairs.append((u,v))
   (x0,y0),(x1,y1),(x2,y2),(x3,y3)=pairs
   assert x0==x and x1==x^alpha and y2==y0^beta and y3==y1^beta
   d=x2^x3^alpha;ir.append((int(d==0)|2*int(y0==y3),d))
 assert not f.read(1)
assert ir==rowread(read('ideal_boom.bin'))
rot=np.frombuffer(read('rot_counts.bin'),np.uint8).reshape(T,8)
sup=np.frombuffer(read('rot_support.bin')[128:],np.uint8).reshape(128,256)
assert np.all(sup.sum(1)==127)
# iid difference projections (for independent distinct input pairs in ideal model, coupling bound).
if not Path('ideal_rot.bin').exists():Path('ideal_rot.bin').write_bytes(os.urandom(T*8*128))
z=np.frombuffer(read('ideal_rot.bin'),np.uint8).reshape(T,8,128);rr=sup[np.arange(128),z].sum(2)
inputs=[int.from_bytes(read('rot_inputs.bin')[i:i+W],'little') for i in range(0,2*T*W,W)]
assert len(set(inputs))==2*T
out=[]
for r in range(8):
 d=dict(round=r+1,actual=stats(a[r*N:(r+1)*N]),ideal=stats(ir[r*N:(r+1)*N]),rot=dict(actual_full=int((rot[:,r]==128).sum()),ideal_full=int((rr[:,r]==128).sum()),actual_mean=float(rot[:,r].mean()),ideal_mean=float(rr[:,r].mean())))
 out.append(d);print(d,flush=True)
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')

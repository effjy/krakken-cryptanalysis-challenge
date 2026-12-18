import numpy as np, json,itertools,math
from scipy.stats import binom
from pathlib import Path
N=65536
mon=[s for k in range(4) for s in itertools.combinations(range(16),k)]
assert len(mon)==697
# columns are packed witness evaluation vectors; ranks exact GF(2)
def rank(z,reverse=False):
    bits=[int.from_bytes(np.packbits((z>>i)&1,bitorder='little').tobytes(),'little') for i in range(16)]
    one=(1<<len(z))-1
    basis={}
    for s in (reversed(mon) if reverse else mon):
        v=one
        for i in s:v &= bits[i]
        while v:
            p=v.bit_length()-1 if not reverse else (v&-v).bit_length()-1
            if p in basis:v^=basis[p]
            else:basis[p]=v;break
    return len(basis)
def pval(k,n,p):return float(min(1,2*min(binom.cdf(k,n,p),binom.sf(k-1,n,p))))
graph=np.array([a+16*c+256*A+4096*((c+A)%16) for a,c,A in itertools.product(range(16),repeat=3)],dtype=np.uint16)
gr=rank(graph);assert gr==rank(graph,True)
print('graph rank',gr,flush=True)
p=np.fromfile('profiles.bin',np.uint8).reshape(N,9,16)
ref=np.fromfile('ideal_y.bin',np.uint8).reshape(N,8,16)
x=p[:,0,:]; rows=[]
for panel,ys in [('actual',p[:,1:,:]),('ideal',ref)]:
 for r in range(8):
  for j in range(16):
   X=x[:,j].astype(np.uint16);Y=ys[:,r,j].astype(np.uint16)
   a=X&15;c=X>>4;A=Y&15;C=Y>>4
   res=(C+32-c-A)&15
   counts=np.bincount(res,minlength=16); nlow=int(counts[::2].sum()); nquad=int(counts[::4].sum()); nzero=int(counts[0]);
   z=X|(Y<<8); z12=(a&7)|((c&7)<<3)|((A&7)<<6)|((C&7)<<9)
   s12=len(np.unique(z12)); s16=len(np.unique(z))
   rk=rank(z[:4096]); rk2=rank(z[:4096],True);assert rk==rk2
   if panel=='actual' and r==0:assert nzero==N and rk<=gr and s12<=512
   p0=pval(nzero,N,1/16);pq=pval(nquad,nlow,1/2)
   rows.append(dict(panel=panel,round=r+1,chain=j,support12=s12,support16=s16,rank=rk,zero=nzero,low=nlow,quad=nquad,p_zero=p0,p_quad=pq,counts=counts.tolist(),flags=int(p0<.01/256)+int(pq<.01/256)))
  rr=rows[-16:]; print(panel,r+1,'rank',min(v['rank'] for v in rr),max(v['rank'] for v in rr),'s12',min(v['support12'] for v in rr),max(v['support12'] for v in rr),'zero',min(v['zero'] for v in rr),max(v['zero'] for v in rr),'flags',sum(v['flags'] for v in rr),flush=True)
Path('results.json').write_text(json.dumps(dict(N=N,graph_rank=gr,tests_per_panel=256,threshold=.01/256,rows=rows),indent=2)+'\n')

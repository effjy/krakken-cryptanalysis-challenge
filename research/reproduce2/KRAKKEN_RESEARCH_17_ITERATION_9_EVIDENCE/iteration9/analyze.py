import numpy as np, json
from scipy.stats import binom
from pathlib import Path
N=2304; W=2048; threshold=.01/(64*2049)
def unique(a):
    return len(np.unique(np.ascontiguousarray(a).view('V256').reshape(-1)))==len(a)
inputs=np.fromfile('inputs.bin',np.uint8).reshape(8,N,2,256)
assert unique(inputs.reshape(-1,256))
assert np.array_equal(inputs[:,:,0,:],np.fromfile('bases.bin',np.uint8).reshape(8,N,256))
ref=np.memmap('ideal_pairs.bin',dtype=np.uint8,mode='r',shape=(8,N,8,2,256))
for r in range(8): assert unique(ref[:,:,r,:,:].reshape(-1,256))
def rank(rows):
    b={}
    for row in rows:
        v=int.from_bytes(row,'little')|(1<<W)
        while v:
            p=v.bit_length()-1
            if p in b:v^=b[p]
            else:b[p]=v;break
        if len(b)==W+1:break
    return len(b)
def pv(k,n):return np.minimum(1.,2*np.minimum(binom.cdf(k,n,.5),binom.sf(k-1,n,.5)))
rows=[]
for panel in ('actual','ideal'):
 a=np.memmap(panel+'.bin',dtype=np.uint8,mode='r',shape=(8,N,8,256))
 for s in range(8):
  for r in range(8):
   x=a[s,:,r,:]; bits=np.unpackbits(x,axis=1,bitorder='little'); counts=bits.sum(0).astype(np.int64); p=pv(counts,N); total=int(counts.sum()); pw=float(pv(total,N*W)); rk=rank(x); zeros=int(np.count_nonzero(~x.any(1))); flags=int((p<threshold).sum())+int(pw<threshold)
   rows.append(dict(panel=panel,s=s,r=r+1,rank=rk,zero=zeros,weight=total/N,constant=int(((counts==0)|(counts==N)).sum()),flags=flags,p_weight=pw,min_p_coordinate=float(p.min()),counts=counts.tolist()))
  print(panel,s,[(x['rank'],x['flags'],x['zero']) for x in rows[-8:]],flush=True)
Path('results.json').write_text(json.dumps(dict(N=N,threshold=threshold,rows=rows),indent=2)+'\n')

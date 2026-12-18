import numpy as np, json, hashlib
from pathlib import Path
from scipy.stats import binom
N=16384; K=8*96*N
carry=[64*((i*7)&31)+(11+[0,7,0,19][i%4]) for i in range(32)]
coords=carry+[64*i+63 for i in range(32)]
dense=np.fromfile('dense_masks.bin',np.uint8).reshape(32,256)
parity=np.array([i.bit_count()%2 for i in range(256)],np.uint8)
assert len(set(coords))==64 and 210 in carry

def fwht(y):
 a=y.copy().astype(np.int32); h=1
 while h<N:
  v=a.reshape(-1,N//(2*h),2,h); x=v[:,:,0,:].copy(); z=v[:,:,1,:].copy(); v[:,:,0,:]=x+z; v[:,:,1,:]=x-z; h*=2
 return a

def panel(path):
 a=np.memmap(path,dtype=np.uint8,mode='r',shape=(N,8,256)); results=[]
 for r in range(8):
  v=np.ascontiguousarray(a[:,r,:]); bits=np.unpackbits(v,axis=1,bitorder='little'); p=np.empty((96,N),np.uint8);p[:64]=bits[:,coords].T
  for j,m in enumerate(dense):p[64+j]=np.bitwise_xor.reduce(parity[v&m],axis=1)
  w=fwht(1-2*p.astype(np.int32)); assert np.all((w.astype(np.int64)**2).sum(axis=1)==N*N)
  ab=np.abs(w); pos=np.unravel_index(ab.argmax(),ab.shape); mx=int(ab[pos]); direct=int(np.sum((1-2*p[pos[0]].astype(np.int32))*np.array([1-2*((i&pos[1]).bit_count()%2) for i in range(N)]))); assert direct==w[pos]
  d=bits[::2]^bits[1::2]; sums=8192-2*d.sum(axis=0,dtype=np.int64); winner=int(np.abs(sums).argmax());
  results.append(dict(round=r+1,max=mx,output_index=int(pos[0]),input_mask=int(pos[1]),signed=int(w[pos]),p_adjusted=min(1.,float(2*binom.sf((N+mx)//2-1,N,.5)*K)),group_max=[int(np.max(ab[i:i+32])) for i in (0,32,64)],rms=float(np.sqrt(np.mean(w.astype(float)**2))),quantiles=np.quantile(ab,[.5,.9,.99,.999]).tolist(),winner=winner,winner_sum=int(sums[winner]),bit210_sum=int(sums[210]),zeros=int((w==0).sum())))
 return results
actual=panel('train.bin'); ideal=panel('ideal_train.bin'); Path('train_results.json').write_text(json.dumps(dict(coordinates=coords,actual=actual,ideal=ideal),indent=2));Path('winners.txt').write_text('\n'.join(str(x['winner']) for x in actual)+'\n')
for x,y in zip(actual,ideal):print(x['round'],x['max'],y['max'],x['p_adjusted'],x['winner'],x['winner_sum'],x['bit210_sum'],flush=True)

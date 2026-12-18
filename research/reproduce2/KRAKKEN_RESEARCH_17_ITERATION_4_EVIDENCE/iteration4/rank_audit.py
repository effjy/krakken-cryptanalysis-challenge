import numpy as np,json
from pathlib import Path
N=16384
def rank(rows,low=False):
 piv={}
 for i,x in enumerate(rows):
  while x:
   b=(x&-x).bit_length() if low else x.bit_length()
   if b not in piv:piv[b]=x;break
   x^=piv[b]
  if len(piv)==2049:return len(piv),i+1
 return len(piv),len(rows)
res={}
for label,path in [('actual','train.bin'),('ideal','ideal_train.bin')]:
 a=np.memmap(path,mode='r',dtype=np.uint8,shape=(N,8,256)); out=[]
 for r in range(8):
  d=a[::2,r]^a[1::2,r]; rows=[int.from_bytes(x.tobytes(),'little')|(1<<2048) for x in d]; hi=rank(rows);lo=rank(rows,True);assert hi==lo;out.append(dict(round=r+1,rank=hi[0],prefix_rows=hi[1]));print(label,r+1,hi,flush=True)
 res[label]=out
Path('ranks.json').write_text(json.dumps(res,indent=2))

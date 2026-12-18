import numpy as np,json
from pathlib import Path
out={}
for name,fn in [('actual','train.bin'),('ideal','ideal_train.bin')]:
 a=np.fromfile(fn,np.uint8).reshape(24,512,8,256); winners=[]
 for r in range(8):
  best=[None,None]
  for k in range(24):
   x=a[k,:,r,:];h=np.bincount((x.astype(np.int32)+256*np.arange(256)).ravel(),minlength=65536).reshape(256,256)
   w=h.copy()
   for s in [1,2,4,8,16,32,64,128]:
    v=w.reshape(256,-1,2*s);l=v[:,:,:s].copy();q=v[:,:,s:].copy();v[:,:,:s]=l+q;v[:,:,s:]=l-q
   j,m=np.unravel_index(np.argmax(abs(w[:,1:])),(256,255));m+=1;score=int((512+abs(w[j,m]))//2)
   cand=dict(round=r+1,kind='parity',direction=k,byte=int(j),mask=int(m),predict=int(w[j,m]<0),train_success=score)
   if best[0] is None or score>best[0]['train_success']:best[0]=cand
   top=np.argsort(-h,axis=1,kind='stable')[:,:128];scores=np.take_along_axis(h,top,axis=1).sum(axis=1);j=int(np.argmax(scores));score=int(scores[j]);cand=dict(round=r+1,kind='balanced_table',direction=k,byte=j,accepted=sorted(map(int,top[j])),train_success=score)
   if best[1] is None or score>best[1]['train_success']:best[1]=cand
  winners+=best
  print(name,r+1,[(w['kind'],w['direction'],w['byte'],w['train_success']) for w in best],flush=True)
 out[name]=winners
Path('winners.json').write_text(json.dumps(out,indent=2))

import numpy as np,json
from scipy.stats import binom
from pathlib import Path
N=2304; TESTS=3*8*2049; cutoff=.01/TESTS
BITS=[11,94,139,210,267,350,395,466,523,606,651,722,779,862,907,978,1035,1118,1163,1234,1291,1374,1419,1490,1547,1630,1675,1746,1803,1886,1931,2002]
def rank(rows,high):
    p={}
    for v in rows:
        while v:
            b=v.bit_length()-1 if high else (v&-v).bit_length()-1
            if b in p:v^=p[b]
            else:p[b]=v;break
    return len(p)
def tail(k,n,p):
    # conservative doubled smaller tail (valid discrete p-value, not probability-ordering)
    return np.minimum(1,2*np.minimum(binom.cdf(k,n,p),binom.sf(np.asarray(k)-1,n,p)))
out={}
for name in ['actual','ideal']:
    a=np.fromfile(name+'.bin',dtype=np.uint8).reshape(3,N,8,256)
    out[name]=[]
    for i in range(3):
        for r in range(8):
            block=a[i,:,r,:]; b=np.unpackbits(block,axis=1,bitorder='little'); count=b.sum(0); rows=[int.from_bytes(x.tobytes(),'little')|(1<<2048) for x in block]; h=rank(rows,True); l=rank(rows,False); assert h==l
            hits32=int((b[:,BITS].sum(1)==0).sum()); hits4=int((b[:,BITS[:4]].sum(1)==0).sum()); pv=tail(count,N,.5); p4=float(tail(hits4,N,1/16));
            out[name].append(dict(order=i+2,round=r+1,rank=h,constant_coords=int(((count==0)|(count==N)).sum()),coord_flags=int((pv<cutoff).sum()),min_coord_p=float(pv.min()),max_abs_corr=float(np.max(np.abs(count.astype(float)*2/N-1))),hits32=hits32,hits4=hits4,p4=p4,flag4=p4<cutoff,weight=float(b.sum(1).mean()),zeros=int((b.sum(1)==0).sum()),counts=count.tolist()))
for x in out['actual']:
    if x['round']==1: assert x['hits32']==N
out['test_count']=TESTS;out['cutoff']=cutoff
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
for name in ['actual','ideal']:
    print(name,'order round rank flags const hits32 hits4 flag4 weight maxcorr')
    for x in out[name]: print(x['order'],x['round'],x['rank'],x['coord_flags'],x['constant_coords'],x['hits32'],x['hits4'],x['flag4'],round(x['weight'],5),round(x['max_abs_corr'],6))

import ctypes as ct
from pathlib import Path
import numpy as np,json
W=ct.c_uint64*32; B=ct.c_uint8*32
lib=ct.CDLL(str(Path('liboriginal.so').resolve())); lib.krakken_permute_scalar_rounds.argtypes=[ct.POINTER(ct.c_uint64),ct.c_int];lib.krakken_hash_scalar.argtypes=[ct.POINTER(ct.c_uint8),ct.c_size_t,ct.POINTER(ct.c_uint8),ct.c_size_t]
raw=Path('bases.bin').read_bytes(); d=Path('directions.bin').read_bytes(); ds=[int.from_bytes(d[i*159:(i+1)*159],'little') for i in range(4)]; a=np.fromfile('actual.bin',np.uint8).reshape(3,2304,8,256)
# verify kernel support, all vertices and independent direction rank again without generator imports
vs=[0]
for v in ds: vs=vs+[v^x for x in vs]
assert len(set(vs))==16
for which in (0,1):
    w=W.from_buffer_copy(ds[which].to_bytes(256,'little'))
    for fn in ('theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar'):getattr(lib,fn)(w)
    for p in range(4):
        for y in range(4):
            if (4*p+y)%2!=which: assert w[8*p+y]==0 and w[8*p+y+4]==0
seen=set();calls=0;hashes=0
for p in range(3):
    for j in range(2304):
        b=int.from_bytes(raw[(p*2304+j)*159:(p*2304+j+1)*159],'little')
        for u in vs[:1<<(p+2)]:
            x=b^u; assert x not in seen;seen.add(x)
        if j not in (0,2303):continue
        for r in range(1,9):
            total=0
            for u in vs[:1<<(p+2)]:
                msg=(b^u).to_bytes(159,'little'); w=W.from_buffer_copy(msg+b'\x86'+bytes(96));lib.krakken_permute_scalar_rounds(w,r);total^=int.from_bytes(bytes(w),'little');calls+=1
                if r==8:
                    h=B(); m=(ct.c_uint8*159).from_buffer_copy(msg);lib.krakken_hash_scalar(h,32,m,159);assert bytes(h)==bytes(w)[:32];hashes+=1
            assert total.to_bytes(256,'little')==a[p,j,r-1].tobytes()
print('PASS: distinct vertices',len(seen),'public prefix API calls',calls,'hash API checks',hashes,'cube/depth sums',3*2*8)

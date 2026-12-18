import ctypes as ct, os, json
from pathlib import Path
lib=ct.CDLL(str(Path('liboriginal.so').resolve())); W=ct.c_uint64*32
names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar']
def prefix(x):
    w=W.from_buffer_copy(x.to_bytes(256,'little'))
    for n in names: getattr(lib,n)(w)
    return int.from_bytes(bytes(w),'little')
cols=[prefix(1<<i) for i in range(1272)]
S=sum(((1<<64)-1)<<(64*w) for p in range(4) for y in range(4) if (4*p+y)%2==0 for w in (8*p+y,8*p+y+4)); T=((1<<2048)-1)^S
def kernel(mask):
    piv={}; K=[]
    for i,col in enumerate(cols):
        v=col&mask; z=1<<i
        while v:
            b=v.bit_length()-1
            if b not in piv: piv[b]=(v,z); break
            w,u=piv[b]; v^=w; z^=u
        if not v: K.append(z)
    return len(piv),K
rA,KA=kernel(T); rB,KB=kernel(S); assert (rA,rB)==(768,768)
raw=os.urandom(2*63+2*159); Path('direction_draws.bin').write_bytes(raw)
def comb(k,b):
    c=int.from_bytes(b,'little'); z=0
    for i,u in enumerate(k):
        if c>>i&1:z^=u
    return z
A=comb(KA,raw[:63]); B=comb(KB,raw[63:126]); C=int.from_bytes(raw[126:285],'little'); D=int.from_bytes(raw[285:],'little'); dirs=[A,B,C,D]; assert A and B and not prefix(A)&T and not prefix(B)&S
sums=[0]
for d in dirs:sums += [v^d for v in sums]
assert len(set(sums))==16
Path('directions.bin').write_bytes(b''.join(x.to_bytes(159,'little') for x in dirs))
n=2304; raw=os.urandom(3*n*159); Path('bases.bin').write_bytes(raw); seen=set()
for panel,k in enumerate((2,3,4)):
    for j in range(n):
        pos=(panel*n+j)*159; x=int.from_bytes(raw[pos:pos+159],'little')
        for y in sums[:1<<k]:
            assert x^y not in seen
            seen.add(x^y)
Path('ideal.bin').write_bytes(os.urandom(3*n*8*256))
Path('setup.json').write_text(json.dumps({'kernel_ranks':[rA,rB],'kernel_dimensions':[len(KA),len(KB)],'directions_hex':[d.to_bytes(159,'little').hex() for d in dirs],'prefix_support_verified':True,'distinct_vertices':len(seen),'n':n},indent=2)+'\n')

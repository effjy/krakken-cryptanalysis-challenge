import ctypes as c,hashlib,sys
assert sys.byteorder=='little'
lib=c.CDLL('./experiments/check04.so')
lib.setup()
N=lambda a:int.from_bytes(a,'little')
def raw(v,n=256):return v.to_bytes(n,'little')
A=c.c_uint64*32
def obj(v):return A.from_buffer_copy(raw(v))
def apply(v,*names):
 a=obj(v)
 for name in names:getattr(lib,name)(a)
 return N(bytes(a))
rc=hashlib.shake_128(b'Krakken-2048 Abyssal v1 - Primary ').digest(2048)
constants=(c.c_uint64*256).from_buffer_copy(rc)
def trace(v,r):
 a=obj(v);buf=(c.c_uint64*160)()
 lib.trace04(a,constants,r,buf)
 return bytes(buf)[:256 if r==1 else 1280]
def real(v,r):
 a=obj(v);lib.krakken_permute_scalar_rounds(a,r);return N(bytes(a))
def add(P,v):
 while v:
  t=v&-v
  if t not in P:P[t]=v;return True
  v^=P[t]
 return False
def orth(P,n):
 for j in range(n):
  v=1<<j
  if v in P:continue
  for t in sorted(P,reverse=True):
   if (P[t]&v).bit_count()%2:v|=t
  yield v
L=lambda v:apply(v,'linear')
F=lambda v:apply(v,'fly')
C=lambda v:apply(v,'sub')
for j in range(2048):
 v=1<<j
 assert L(v)==apply(v,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar')
 assert F(v)==apply(v,'butterfly_diffusion_scalar')
print('basis 2048 OK')
rows=open('evidence/rate.txt').read().splitlines()
line=[l.split() for l in rows if l.startswith('witness 8 5 5')][-1]
x=N(bytes.fromhex(line[5])+b'\x86');d=N(bytes.fromhex(line[7]))
mask,val=[int(v,16) for v in next(l for l in rows if l.startswith('fixed bits')).split()[-2:]]
def keys(v):return [i for i in range(256) if not i&32 and (raw(v)[i] or raw(v)[i^36])]
K=keys(L(d))
def project(w):return N(bytes(raw(w)[j]^raw(w)[j^36] for j in K))
# Incremental independent columns, tag bits above the 40 constraints
P={};bs=[]
for j in range(1272):
 t=project(L(1<<j))|(1<<(40+j))
 while t%(1<<40):
  b=t&-t
  if b not in P:P[b]=t;break
  t^=P[b]
 else:bs.append(t>>40)
assert len(bs)==1232 and all(project(L(v))==0 for v in bs)
tables=[]
for j in range(0,1232,8):
 a=[0]
 for t in bs[j:j+8]:a+=[v^t for v in a]
 tables.append(a)
def sample(i):
 u=x
 for a,b in zip(tables,hashlib.shake_128(raw(i,4)).digest(154)):u^=a[b]
 return u
def diff(u,r):
 a,b=trace(u,r),trace(u^d,r)
 if r==8:
  assert N(a[-256:])==real(u,8) and N(b[-256:])==real(u^d,8)
 return [N(a[j:j+256])^N(b[j:j+256]) for j in range(0,len(a),256)]
P=[{} for _ in range(5)]
first=diff(sample(0),8)
assert first[0]&mask==val
def stats(p):
 v=0
 for z in p.values():v|=z
 return len(p),2048-v.bit_count()
for i in range(2304):
 for j,v in enumerate(diff(sample(i),8 if i<2304 else 1)):
  if j==0:assert v&mask==val
  add(P[j],v^first[j])
 if i==2303:print('2304 ranks and fixed',list(map(stats,P)),flush=True)
gaps=list(orth(P[0],2048))
for i in range(2304,16384):
 v=diff(sample(i),1)[0]^first[0]
 assert not v&mask
 if any((t&v).bit_count()%2 for t in gaps):add(P[0],v)
print('16384',stats(P[0]))
missing=[v for v in orth(P[0],2048) if v&~mask]
print('residual masks',list(map(hex,missing)))
for i in range(16384,262144):
 if len(P[0])==1958:break
 v=diff(sample(i),1)[0]^first[0]
 assert not v&mask
 if any((v&t).bit_count()%2 for t in missing):
  if not add(P[0],v):continue
  print('new pivot sample',i,stats(P[0]))
print('stop',i,stats(P[0]))

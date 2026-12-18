import ctypes as ct,itertools as it,collections,sys,re
from functools import reduce
from operator import xor
R=range(8)
rho=list(map(int,re.findall(r'\d+',open('krakken.c').read().split('int rho[32] = {')[1].split('}')[0])))
def rot(x,n):
 n%=64
 return ((x<<n)|(x>>(64-n)))&((1<<64)-1)
def mul(x,k):
 z=0
 while k:
  if k&1:z^=x
  x=(x<<1)^(285 if x&128 else 0);k>>=1
 return z
def mix(a):
 return [reduce(xor,(mul(a[(i+j)%8],k) for j,k in enumerate([1,1,4,1,8,5,2,9]))) for i in R]
def end(z,y):
 return sum(rot(v,rho[4*c+y])<<(64*(4*((c+3*y)%8)+y)) for c,v in enumerate(z))
def cells(w):
 d={}
 while w:
  b=(w&-w).bit_length()-1;j=b//8
  v=w>>(8*j)&255;w^=v<<(8*j)
  k=j^36 if j&32 else j
  d[k]=d.get(k,0)|(v<<(8 if j&32 else 0))
 return d
def kernel(cols):
 p={};out=[]
 for i,v in enumerate(cols):
  a=1<<i
  while v:
   j=v.bit_length()
   if j not in p:p[j]=v,a;break
   u,b=p[j];v^=u;a^=b
  if not v:out.append(a)
 return out
def lin(cols,x):
 return reduce(xor,(v for i,v in enumerate(cols) if x>>i&1),0)
def search(y,indices,limit):
 cols=[end(mix([(1<<b) if i==j else 0 for j in R]),y) for i in indices for b in R]
 keys=sorted(cells(reduce(int.__or__,cols)))
 print('row,indices,keys',y,indices,len(keys))
 for n in range(2,limit+1):
  hist=collections.Counter();examples=[]
  for sub in it.combinations(keys,n):
   mask=sum(255<<(8*j) for k in sub for j in (k,k^36))
   basis=kernel([v&~mask for v in cols])
   hist[len(basis)]+=1
   for h in range(1,1<<len(basis)):
    x=lin(basis,h);examples.append((x,lin(cols,x)))
  print(n,hist)
  if examples and n==limit:
   print(hex(examples[0][0]),cells(examples[0][1]));return examples
S=[int(x,16) for x in re.findall(r'0x[\da-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
def options(v):
 p,q=v&255,v>>8
 return [i for i in range(256) if p==q or S[i]^S[i^p^q]==q]
def words(x):return [(x>>(64*i))&((1<<64)-1) for i in range(32)]
def pack(a):return sum(v<<(64*i) for i,v in enumerate(a))
def theta(a):
 p=[reduce(xor,a[i:i+4]) for i in range(0,32,4)]
 return [v^rot(p[i//4-1],-1)^p[(i//4+1)%8] for i,v in enumerate(a)]
def prefix(x):
 a=theta(words(x));w=0
 for y,j in it.product(range(4),R):
  w^=end([t<<(8*j) for t in mix([(v>>(8*j))&255 for v in a[y::4]])],y)
 return w
def delta(x,y,j):
 a=[0]*32
 for c in (1,2,3):a[4*c+y]=(x>>(8*(c-1))&255)<<(8*j)
 return pack(theta(a))
def butterfly(x):
 a=words(x)
 for k,r in enumerate([13,23,37,41,53]):
  for i in range(32):
   j=i^(1<<k)
   if i<j:a[i]^=a[j];a[j]^=rot(a[i],r)
 return a
def proj(x):return sum(((x>>(64*(7*i%32)+[11,18,11,30][i%4]))&1)<<i for i in range(32))
def pred(x):
 a=butterfly(x)
 return sum((((a[i] if i%4<2 else 0)^a[i^2]^(a[i|2]>>17))&1)<<i for i in range(32))
def rank(cols):return len(cols)-len(kernel(cols))
def pc(w):
 return [pred(1<<(8*j+b)) for k in cells(w) for j in (k,k^36) for b in R]
U=ct.c_uint64;A=U*32
lib=ct.CDLL('./experiments/rate.so')
def call(x,*names):
 a=A(*words(x))
 for name in names:getattr(lib,name)(a)
 return pack(a)
def rnd(x,r):
 a=A(*words(x));lib.krakken_permute_scalar_rounds(a,r);return pack(a)
names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar']
assert sys.byteorder=='little' and sorted(S)==list(range(256))
for i in range(2048):
 x=1<<i
 assert prefix(x)==call(x,*names)
 assert pack(butterfly(x))==call(x,'butterfly_diffusion_scalar')
print('all basis checks passed')
for y in range(4):
 ex=search(y,[1,2,3],5)
 for x,w in sorted(set(ex or [])):
  if len(cells(w))==4 or all(options(v) for v in cells(w).values()):
   print('candidate',hex(x),cells(w),[len(options(v)) for v in cells(w).values()])
   print('ranks',[rank(pc(prefix(delta(x,y,j)))) for j in R])
 search(y,list(range(5)),2)
for y in range(4):
 for i,j in it.combinations(R,2):
  cols=[mix([int(c==h)<<b for c in R]) for h in [1,2,3] for b in R]
  for h in kernel([v[i]+256*v[j] for v in cols]):
   w=prefix(delta(h,y,0))
   if sum(bool(v&255)+bool(v>>8) for v in cells(w).values())==6:print('six',y,hex(h));break
  else:continue
  break
def pad(m):
 assert len(m)<160
 return int.from_bytes(m+b'\x06','little')^(128<<1272)
def check(m):
 buf=ct.create_string_buffer(160)
 lib.krakken_hash_scalar(buf,160,m,len(m))
 assert buf.raw==rnd(pad(m),8).to_bytes(256,'little')[:160]
def activity(x,d):
 w=prefix(d);z=call(prefix(x),'chi_scalar')^call(prefix(x^d),'chi_scalar')
 assert set(cells(z))==set(cells(w))
 n=lambda v:sum(bool(t&255)+bool(t>>8) for t in cells(v).values())
 assert proj(rnd(x,1)^rnd(x^d,1))==pred(z)
 return n(w),len(cells(w)),n(z),z
def witness(d,m):
 m2=bytes(a^b for a,b in zip(m,d.to_bytes(len(m),'little')))
 check(m);check(m2)
 a,b,c,z=activity(pad(m),d)
 print('witness',a,b,c,'base',m.hex(),'xor',d.to_bytes(len(m),'little').hex(),'chi xor',cells(z))
 return a,b,c,z
assert witness(delta(0x40414,2,0),bytes(153))[0]==6
d=delta(0xadb46a,1,2)
assert witness(d,bytes(155))[1]==4
cols=pc(prefix(d))
print('four projected basis',*[hex(c) for i,c in enumerate(cols) if rank(cols[:i+1])>rank(cols[:i])])
for r in (1,2,8):
 v=[proj(rnd(pad(i.to_bytes(155,'little')),r)^rnd(pad(i.to_bytes(155,'little'))^d,r)) for i in range(256)]
 print('countertest',r,rank(v),rank(cols+v))
d=delta(0x64bda0,1,0)
keys=sorted(cells(prefix(d)))
def select(w):
 return sum((((w>>(8*k))^(w>>(8*(k^36))))&255)<<(8*i) for i,k in enumerate(keys))
target=sum(options(cells(prefix(d))[k])[0]<<(8*i) for i,k in enumerate(keys))
def low(x):return (x&-x).bit_length()-1
for size in (153,158,159):
 if size==158:
  d=delta(0x64bda0,1,5)
  keys=sorted(cells(prefix(d)))
  target=sum(options(cells(prefix(d))[k])[0]<<(8*i) for i,k in enumerate(keys))
 cols=[select(prefix(1<<i)) for i in range(size*8)]
 print('constraint rank',size,rank(cols))
 goal=target^select(prefix(pad(bytes(size))))
 basis=kernel(cols+[goal])
 assert basis[-1]>>len(cols)
 m=(basis[-1]^(1<<len(cols))).to_bytes(size,'little')
 a,b,c,z=witness(d,m)
 assert c==5 and select(prefix(pad(m)))==target
 print('predicted projection',hex(pred(z)))
 for h in basis[:32]:
  assert activity(pad(m)^h,d)[3]==z
# For each addition, below the first active operand bit the XOR is zero;
# at that bit it equals the XOR of the two operand differences.
def fixed(z):
 a=butterfly(z);mask=value=0
 for i in range(32):
  if i%4>=2:continue
  B=a[i+2];F=B^(B>>17);A0=a[i]
  n=min(low(A0|F)+1 if A0|F else 64,64)
  D=A0^F
  for j,t in [(i,D),(i+2,B^D^(D<<31))]:
   if j!=i:n=min(n,low(B|D|(D<<31))+1 if B|D else 64)
   k=(1<<n)-1;r=[11,18,11,30][j%4];s=64*(7*j%32)
   mask|=rot(k,r)<<s;value|=rot(t&k,r)<<s
 return mask,value
mask,value=fixed(z)
print('fixed bits',mask.bit_count(),(mask%2**1280).bit_count(),hex(mask),hex(value))
for h in [0]+basis[:-1]:
 x=pad(m)^h
 assert (rnd(x,1)^rnd(x^d,1))&mask==value

for t in [0x64bda0,0x70a4c9,0xf6d8c7]:
 for j in R:
  dd=delta(t,1,j)
  zz=sum((v>>8)<<(8*k) for k,v in cells(prefix(dd)).items())
  mm,vv=fixed(zz)
  print('scan',hex(t),j,(dd.bit_length()+7)//8,mm.bit_count(),(mm%2**1280).bit_count())
for j in R:
 dd=delta(0xadb46a,1,j)
 print('four length',j,(dd.bit_length()+7)//8,dd>>1272)
assert mask.bit_count()==90 and (mask%2**1280).bit_count()==60
for r in (2,8):
 x=pad(m)
 print('failed extension',r,(((rnd(x,r)^rnd(x^d,r))^value)&mask%2**1280).bit_count())

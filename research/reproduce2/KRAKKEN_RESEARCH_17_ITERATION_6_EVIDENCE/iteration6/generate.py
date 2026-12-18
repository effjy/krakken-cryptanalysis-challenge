import ctypes as C, pathlib as P, re, os, json
from hashlib import sha256
W=C.c_uint64*32
lib=C.CDLL('./libprefix.so'); lib.prefix.argtypes=[C.POINTER(C.c_uint64)]
lib.butterfly_diffusion_scalar.argtypes=[C.POINTER(C.c_uint64)]
def transform(x,func):
 w=W.from_buffer_copy(x.to_bytes(256,'little'));func(w);return int.from_bytes(bytes(w),'little')
def pref(x):return transform(x,lib.prefix)
def byt(x,j):return (x>>(8*j))&255
sbox=bytes(int(x,16) for x in re.findall(r'0x([0-9A-Fa-f]{2})',P.Path('krakken.h').read_text().split('ABYSSAL_SBOX[256]')[1].split('};')[0]));assert len(sbox)==256
D=int.from_bytes(P.Path('delta.bin').read_bytes(),'little');Z=pref(D);cells=[];post=0
for a in range(32):
 if a&4:continue
 for j in range(8):
  ia=8*a+j;ib=8*(a+4)+(j^4);da,db=byt(Z,ia),byt(Z,ib);dx=da^db
  if da or db:
   roots=[t for t in range(256) if sbox[t]^sbox[t^dx]==db];assert dx and len(roots)==2
   cells.append((ia,ib,da,db,roots));post|=db<<(8*ia)
assert len(cells)==5
pad=0x86<<1272
def obs(z):return sum((byt(z,a)^byt(z,b))<<(8*i) for i,(a,b,*_) in enumerate(cells))
cols=[obs(pref(1<<i)) for i in range(1272)];basis={}
for i,c in enumerate(cols):
 v=1<<i
 while c:
  p=c.bit_length()-1
  if p not in basis:basis[p]=(c,v);break
  c^=basis[p][0];v^=basis[p][1]
assert len(basis)==40
def solve(c):
 v=0
 while c:
  a,b=basis[c.bit_length()-1];c^=a;v^=b
 return v
raw=P.Path('draws.bin')
if not raw.exists():raw.write_bytes(os.urandom(2*4096*159+4096))
data=raw.read_bytes();bases=[];seen=set()
for p in range(2):
 for i in range(4096):
  k=p*4096+i;x=int.from_bytes(data[k*159:(k+1)*159],'little')
  if p:
   t=sum(c[4][(data[2*4096*159+i]>>j)&1]<<(8*j) for j,c in enumerate(cells));x^=solve(obs(pref(x|pad))^t);assert obs(pref(x|pad))==t
  assert x not in seen and x^D not in seen;seen.update([x,x^D]);bases.append(x.to_bytes(159,'little'))
P.Path('bases.bin').write_bytes(b''.join(bases));ideal=P.Path('ideal.bin')
if not ideal.exists():ideal.write_bytes(os.urandom(2*4096*8*256))
B=transform(post,lib.butterfly_diffusion_scalar);words=[(B>>(64*i))&((1<<64)-1) for i in range(32)]
mask=val=0
for i in range(0,32,4):
 for j in range(2):
  a,c=words[i+j],words[i+j+2];v=(a^c^(c>>17))&1;vv=(c^v)&1
  for w,b,bv in [(i+j,7 if j else 0,v),(i+j+2,19 if j else 0,vv)]:
   idx=64*((w*7)&31)+(b+11)%64;mask|=1<<idx;val|=bv<<idx
assert val
P.Path('mask.bin').write_bytes(mask.to_bytes(256,'little')+val.to_bytes(256,'little'))
P.Path('setup.json').write_text(json.dumps(dict(cells=cells,rank=40,mask_weight=mask.bit_count(),digest_mask_weight=(mask&((1<<256)-1)).bit_count(),delta_sha256=sha256(P.Path('delta.bin').read_bytes()).hexdigest(),unique_queries=len(seen)),indent=2)+'\n')
print(P.Path('setup.json').read_text())

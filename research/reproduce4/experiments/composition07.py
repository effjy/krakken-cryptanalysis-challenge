exec(open('experiments/domain07.py').read().split('def row')[0])
import re,collections
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
for d in range(1,256):
 p={};z=S[0]^S[d]
 for i in range(256):add(p,S[i]^S[i^d]^z)
 assert len(p)==8
print('all nonzero S derivatives full affine span')
def rotproj(w):
 return sum((w>>(64*(i*7%32)+[11,18,11,30][i%4])&1)<<i for i in range(32))
def projection(w):
 a=obj(w)
 lib.butterfly_diffusion_scalar(a);lib.pressure_arx_scalar(a);lib.ink_cloud_shuffle(a)
 return rotproj(N(bytes(a)))
P=[projection(1<<i) for i in range(2048)]
unseen=[];hist=collections.Counter()
for i in range(256):
 if i&32:continue
 p={}
 for j in range(8):add(p,P[8*(i^36)+j])
 n=len(p)
 if n==0:unseen.append(i)
 for j in range(8):add(p,P[8*i+j])
 hist[n,len(p)]+=1
print('ranks',sorted(hist.items()),'unseen odd',unseen)
def invfirst(w):
 a=obj(w);lib.butterfly_diffusion_scalar(a);lib.pressure_arx_scalar(a);lib.ink_cloud_shuffle(a)
 return N(bytes(a))
for j in range(256):
 a=N(hashlib.shake_128(raw(j,2)).digest(256))
 assert projection(a)==__import__('functools').reduce(int.__xor__,(v for i,v in enumerate(P) if a>>i&1),0)
# evaluate powers of B independently via scalar on one-bit lanes, extend by rotation
def mulcol(z):
 return F(z)
unit=N(bytes([1]+[0]*7)*32)
for k in (1,2,3,6,12,24,48,64,96,192):
 piv={}
 for j in range(32):
  x=1<<(64*j);v=x
  for _ in range(k):v=mulcol(v)
  v^=x
  for t in range(64):
   add(piv,v)
   v=((v<<1)&(2**2048-1-unit))|((v>>63)&unit)
 print('B power,fixed dimension',k,2048-len(piv))
for g in (L,lambda v:F(L(v)),lambda v:L(F(v))):
 p={}
 for i in range(2048):add(p,g(1<<i)^(1<<i))
 print('linear fixed dimension',2048-len(p))

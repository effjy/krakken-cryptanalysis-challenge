from fractions import Fraction as F
from functools import lru_cache
import subprocess,sys,re,hashlib,math
assert sys.byteorder=='little'
raw=subprocess.check_output([sys.argv[1]])
assert len(raw)==4096*256
print('basis',hashlib.sha256(raw).hexdigest())
cols=[int.from_bytes(raw[i:i+256],'little') for i in range(0,len(raw),256)]
def bits(x):
 while x:
  yield (x&-x).bit_length()-1
  x&=x-1
def apply(a,x):
 r=0
 for i in bits(x):r^=a[i]
 return r
def insert(p,x):
 while x:
  j=x.bit_length()-1
  if j not in p:p[j]=x;return True
  x^=p[j]
 return False
def span(xs):
 p={}
 for x in xs:insert(p,x)
 return p
def inverse(a):
 p=span((x<<2048)|(1<<i) for i,x in enumerate(a))
 assert min(p)==2048
 ans=[]
 for j in range(2048):
  x=1<<(2048+j)
  while x>>2048:x^=p[x.bit_length()-1]
  assert apply(a,x)==1<<j
  ans.append(x)
 return ans
def transpose(a):
 rows=[0]*2048
 for j,x in enumerate(a):
  for i in bits(x):rows[i]|=1<<j
 return rows
L,B=cols[:2048],cols[2048:]
LT,BT=transpose(L[:1272]),transpose(B)
pairs=[(8*(8*p+y)+j,8*(8*p+y+4)+(j^4)) for p in range(4) for y in range(4) for j in range(8)]
def coord(i,j):
 return 64*(7*i%32)+(j+11+[0,7,0,19][i%4])%64
def carry(i):
 j=i&~2
 return BT[64*j]^BT[64*(j+2)+17]^(0 if i&2 else BT[64*(j+2)])
S=bytes(int(x,16) for x in re.findall('0x..',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0]))
assert len(set(S))==256
def fwht(a):
 h=1
 while h<len(a):
  for k in range(0,len(a),2*h):
   for i in range(k,k+h):a[i],a[i+h]=a[i]+a[i+h],a[i]-a[i+h]
  h*=2
 return a
def sign(x):return 1-2*(x.bit_count()%2)
W=[fwht([sign(q&x) for x in S]) for q in range(256)]
assert all(sum(v*v for v in row)==65536 for row in W)
mx=[max(map(abs,row)) for row in W]
print('byte Walsh max',max(mx[1:]))
@lru_cache(None)
def cell(p,q):
 return max(mx[p^t]*abs(W[q][t]) for t in range(256))
print('cell Walsh max',max(cell(p,q) for p in range(256) for q in range(256) if p or q))
def bound(mask,restricted=False):
 n=1;rows=[];active=0
 for a,b in pairs:
  p,q=mask>>(8*a)&255,mask>>(8*b)&255
  if not p|q:continue
  active+=1
  n*=cell(p,q)//(1 if q else 256)
  rows.extend(LT[8*a+i]^LT[8*b+i] for i in range(8))
  if q:rows.extend(LT[8*b:8*b+8])
 r=len(span(rows)) if restricted else len(rows)
 return F(n,1<<r),active,len(rows),r
for i in range(32):
 m=carry(i)
 c,k,_,_=bound(m)
 print('bit',coord(i,0),'cells',k,'maximum',c.numerator,'/ 2^',c.denominator.bit_length()-1)
 assert c<=F(1,2**360) and (c==F(1,2**360))==(coord(i,0) in (395,907))
for i in (0,14,-1):
 m=carry(i) if i>=0 else carry(0)^carry(14)
 c,k,n,r=bound(m,True)
 print('H159',i,k,n,r,c.numerator,c.denominator.bit_length()-1)
def projection(x):
 return sum(((x>>coord(i,0))&15)<<(4*i) for i in range(32))
def dual(p,n):
 for i in range(n):
  if i in p:continue
  z=1<<i
  for j in sorted(p):
   if (p[j]&z).bit_count()%2:z|=1<<j
  yield z
LI=inverse(L);BI=inverse(B)
g=BI[64*21+63]
dirs=[]
for a,b in pairs:
 for j in range(8):
  if g>>(8*a)&255:dirs.append(projection(LI[8*a+j]))
  if g>>(8*b)&255:dirs.append(projection(LI[8*a+j]^LI[8*b+j]))
rel=span(dirs)
print('directions,rank',len(dirs),len(rel))
V10=[]
for x in dual(rel,128):
 assert all(not (x>>(4*i)&15) for i in range(1,32,2))
 V10.append(sum((x>>(8*i)&15)<<(4*i) for i in range(16)))
V8=[int(x,16) for x in '5706322518f14001 25f6a8800d7a6002 263758c061457404 40935ac6a3a71608 775a68a52fd48020 51092f872ab0b250 57f8e1350f7e8310 35bf51412975fc90'.split()]
print('basis',list(map(hex,V10)))
assert len(V10)==10 and len(span(V8))==8 and len(span(V8+V10))==10
def pressure(x):
 a,z,h=x&15,x>>4&15,x>>8
 u=(a+(z^h))&15
 return u+16*((z+u)&15)
P=[pressure(i) for i in range(4096)]
@lru_cache(None)
def spec(m):
 w=fwht([sign(v&m) for v in P])
 support=[i for i,a in enumerate(w) if a]
 base=support[0]
 return F(sum(map(abs,w)),4096),base,list(span(x^base for x in support).values()),support
def through(c):
 a=256*c
 return BT[a:a+4]+BT[a+128:a+132]+BT[a+145:a+149]
for m in range(1,16):
 l,_,_,s=spec(m)
 costs=[bound(apply(through(0),x),True)[0] for x in s]
 cap=l*max(costs)
 print('nibble',m,l,len(s),cap.numerator,cap.denominator.bit_length()-1)
 assert cap<=5*F(1,2**432)
def incompatible(p,q):
 u=p.copy()
 for x in q.values():
  if insert(u,x) and 0 in u:return True
 return False
def estimate(m):
 off=0;D=[];norm=F(1)
 for c in range(8):
  l,b,ds,_=spec(m>>(8*c)&255)
  norm*=l
  a=through(c)
  off^=apply(a,b)
  D.extend(apply(a,x) for x in ds)
 rows=[(off>>i)&1 for i in range(2048)]
 for j,x in enumerate(D,1):
  for i in bits(x):rows[i]|=1<<j
 systems=[]
 for a,b in pairs:
  p=span(rows[8*a:8*a+8]+rows[8*b:8*b+8])
  if 0 not in p:systems.append(p)
 edges=[set() for _ in systems]
 for i,p in enumerate(systems):
  for j in range(i):
   if incompatible(p,systems[j]):
    edges[i].add(j);edges[j].add(i)
 def cover(order):
  left=set(range(len(edges)));k=0
  while left:
   avail=left.copy()
   while avail:
    v=order(avail,key=lambda t:(len(edges[t]&avail),-t))
    left.remove(v)
    avail&=edges[v]
   k+=1
  return k
 k=128-min(cover(max),cover(min))
 return norm,k
sub={apply(V8,i) for i in range(1,256)}
for i in range(1,1024):
 m=apply(V10,i)
 l,k=estimate(m)
 print('cap',hex(m),int(m in sub),l,k)

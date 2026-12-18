def low(x):return (x&-x).bit_length()-1
import hashlib
s=open('experiments/rate.py').read().replace('rate.so','third.so')
exec(s.split('for i in range(2048):')[0])
exec(s[s.index('def pad'):s.index('def check')])
exec(s[s.index('def fixed'):s.index('mask,value=fixed')])
line=[l for l in open('evidence/rate.txt') if l.startswith('witness 8 5 5')][-1].split()
x=pad(bytes.fromhex(line[5]));d=int.from_bytes(bytes.fromhex(line[7]),'little')
z=call(prefix(x),'chi_scalar')^call(prefix(x^d),'chi_scalar')
mask,val=fixed(z)
print('visible',[(n,(mask%2**n).bit_count(),(val%2**n).bit_count()) for n in (128,224,256,384,512,1280,2048)])
def affine(v):return rank([t^v[0] for t in v[1:]])
def pressure(a):
 a=words(a);M=(1<<64)-1
 for i in range(32):
  if i%4>=2:continue
  b=a[i+2];u=(a[i]+(b^(b>>17)))&M
  a[i]=rot(u,7*(i%2));a[i+2]=rot((b+(u^(u<<31)))&M,19*(i%2))
 return pack(a)
def route(t):return pack([rot(words(t)[23*i%32],11) for i in range(32)])
def show(v):
 w=reduce(int.__or__,[u^v[0] for u in v])
 print('affine',affine(v),'fixed',2048-w.bit_count(),'extra',w.bit_count()-affine(v))
keys=sorted(cells(prefix(d)))
def sel(w):return sum((((w>>(8*k))^(w>>(8*(k^36))))&255)<<(8*i) for i,k in enumerate(keys))
bs=kernel([sel(prefix(1<<i)) for i in range(1272)])
assert len(bs)==1232 and d==delta(0x64bda0,1,5)
def sample(i):return int.from_bytes(hashlib.shake_128(i.to_bytes(4,'little')).digest(154),'little')
def pair(u,fn):return fn(u)^fn(u^d)
V=[[] for _ in range(5)]
for i in range(2304):
 u=x^lin(bs,sample(i))
 a,b=rnd(u,1),rnd(u^d,1)
 c,e=call(a,*names),call(b,*names)
 f=call(c,'chi_scalar')^call(e,'chi_scalar')
 assert (a^b)&mask==val
 if i<8:
  assert prefix(a)==c and prefix(b)==e
  for w in (u,u^d):
   h=pack(butterfly(call(prefix(w),'chi_scalar')))
   assert pressure(h)==call(h,'pressure_arx_scalar')
 for v,t in zip(V,[a^b,c^e,f,pair(u,lambda w:rnd(w,2)),pair(u,lambda w:rnd(w,8))]):v.append(t)
for v in V:show(v)
print('unexpected sample constants',hex(((1<<2048)-1)^mask^reduce(int.__or__,[t^V[0][0] for t in V[0]])))
for i in range(2304,16384):
 u=x^lin(bs,sample(i))
 V[0].append(rnd(u,1)^rnd(u^d,1))
show(V[0])
print('verified previous mask',tuple(int(v,16) for v in next(l for l in open('evidence/rate.txt') if l.startswith('fixed bits')).split()[-2:])==(mask,val))

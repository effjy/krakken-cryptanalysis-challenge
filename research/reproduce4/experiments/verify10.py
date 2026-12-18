exec(open('experiments/base08.py').read().replace('check08.so','check10.so'))
lib.prepare10()
def back(w):
 x=obj(w)
 lib.back10(x,constants)
 return N(bytes(x))
def rank_hi(P,x):
 while x:
  i=x.bit_length()
  if i not in P:P[i]=x;return
  x^=P[i]
def H(m,l):
 b=c.create_string_buffer(l)
 lib.krakken_hash_scalar(b,l,m,len(m))
 return N(b.raw)
R={};G={};h=hashlib.sha256();v=0
for i in range(4200):
 w=real(v,8)
 assert back(w)==v
 if i<2050:
  h.update(raw(w));rank_hi(R,w)
  if i>=2045:print('orbit',i+1,len(R))
 rank_hi(G,(v<<2049)|(w<<1)|1)
 v=w
assert len(R)==2048 and len(G)==4097
print('orbit hash',h.hexdigest(),'graph affine',len(G)-1)
R={};G={};T={}
for i in range(5250):
 m=hashlib.shake_128(b'09'+raw(i,4)).digest(159)
 w=real(N(m+b'\x86'),8)
 z=H(m,480)
 assert z%(1<<1280)==w%(1<<1280) and back(w)==N(m+b'\x86')
 if i<3456:
  rank_hi(R,(w<<1273)|(N(m)<<1)|1)
  rank_hi(T,((z%(1<<1280))<<1273)|(N(m)<<1)|1)
 rank_hi(G,(z<<1273)|(N(m)<<1)|1)
print('159 affine full state, rate, three blocks',len(R)-1,len(T)-1,len(G)-1)
assert (len(R),len(T),len(G))==(3321,2553,5113)
lib.init_rc_vectors()
lib.rc_get.restype=c.POINTER(c.c_uint64)
D={}
for i in range(8):
 b=c.string_at(lib.rc_get(i),256)
 assert b==rc[256*i:256*(i+1)]
 rank_hi(D,N(b))
print('constant rank',len(D));assert len(D)==8
for i in range(128):
 w=N(hashlib.shake_128(b'reverse'+raw(i,2)).digest(256))
 assert real(back(w),8)==w
print('arbitrary reverse passes 128')

exec(open('experiments/base08.py').read().replace('check08.so','check09.so'))
lib.init_rc_vectors()
lib.rc_get.restype=c.POINTER(c.c_uint64)
D=[apply(N(c.string_at(lib.rc_get(i),256)),'ink_cloud_shuffle') for i in range(8)]
def rank_hi(vectors):
 p={}
 for x in vectors:
  while x:
   i=x.bit_length()
   if i not in p:p[i]=x;break
   x^=p[i]
 return len(p)
print('round translations',rank_hi(D),'differences',rank_hi([t^D[0] for t in D]))
names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar','butterfly_diffusion_scalar','pressure_arx_scalar','ink_cloud_shuffle']
for i in range(16):
 x=N(hashlib.shake_128(raw(i,4)).digest(256));v=x
 for j in range(8):
  v=apply(v,*names)^D[j]
  assert v==real(x,j+1)
print('indexed decomposition checks passed')
def orbit():
 x=0
 for i in range(4200):
  y=real(x,8)
  yield x,y
  x=y
O=list(orbit())
print('high pivots',rank_hi(y for x,y in O[:2050]),rank_hi(x|(y<<2048)|(1<<4096) for x,y in O))
# Independent enumeration via model trace
for n in [1,2]:
 V=[]
 for i in range(1<<(8*n)):
  x=i|(6<<(8*n))|(128<<1272)
  w=N(trace(x,1))
  V.append(sum(((w>>(64*j+[11,30,11,18][j%4]))&1)<<j for j in range(32)))
 for d in (range(1,256) if n==1 else [1,256,257,65535]):
  cnt=collections.Counter(z^V[i^d] for i,z in enumerate(V))
  assert max(cnt.values())==(4 if d==257 else 2)
  if d==257:
   for val,freq in cnt.items():
    if freq==4:print('collision direction 257',hex(val),[i for i,v in enumerate(V) if v^V[i^d]==val])
print('short checks passed')

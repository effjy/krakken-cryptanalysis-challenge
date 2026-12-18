exec(open('experiments/verify10.py').read().split('R={};G={}')[0].replace('check10.so','check12.so'))
def features(x):
 v=0
 for i in range(1,128):
  v=(v<<i)^((x&((1<<i)-1)) if x>>i&1 else 0)
 return v
mask=(1<<64)-1
for domain,n,w in [('F',2048,2048),('hash',1272,1280)]:
 D=1+n+w+8128
 p={};h=hashlib.sha256()
 for i in range(D+32):
  m=hashlib.shake_128(b'K12'+raw(i,4)).digest(n//8)
  x=N(m)
  y=real(x,8) if domain=='F' else H(m,160)
  if i<32:
   u=x if domain=='F' else x^(134<<1272)
   assert y==N(trace(u,8)[1024:])%(1<<w)
  z=(x&mask)|((y&mask)<<64)
  v=(features(z)<<(n+w+1))^(y<<(n+1))^(x<<1)^1
  if i==0:
   assert features(z)==sum(((z>>j)&(z>>k)&1)<<l for l,(j,k) in enumerate(( (j,k) for j in range(127,0,-1) for k in range(j))))
  h.update(raw(v,(D+7)//8));rank_hi(p,v)
  if i+1 in [D-1,D,D+32]:print(domain,i+1,len(p))
 print(domain,h.hexdigest())
 assert len(p)==D

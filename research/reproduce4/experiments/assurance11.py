exec(open('experiments/degree11.py').read().split('def examine')[0])
def model(x):return N(trace(x,8)[1024:])
for n in list(range(321))+[479,480,481,639,640,641]:
 m=hashlib.shake_128(b'11'+raw(n,2)).digest(n)
 b=bytearray(m)+bytearray(160-n%160)
 b[n]^=6;b[-1]^=128
 x=0
 for j in range(0,len(b),160):x=model(x^N(b[j:j+160]))
 z=b''
 for i in range(4):
  z+=raw(x)[:160]
  if i<3:x=model(x)
 for k in (0,1,32,159,160,161,319,320,321,479,480,481,640):
  assert raw(H(m,k),k)==z[:k]
print('327 messages x 13 prefixes')
for i in range(2050):
 x=(1<<i) if i<2048 else (0 if i==2048 else (1<<2048)-1)
 assert real(x,-1)==x==real(x,0)
 assert model(x)==real(x,9)==real(x,8)
 assert back(model(x))==x==model(back(x))
print('basis zero ones pass')
P={};Q={};v=0
for i in range(4200):
 w=model(v)
 if i<2050:add(P,w)
 add(Q,v|(w<<2048)|(1<<4096));v=w
print('model orbit and graph',len(P),len(Q)-1)
assert len(P)==2048 and len(Q)==4097
a=[H(bytes([i]),480) for i in range(256)]
for width in (256,264,1280,3840):
 B={};mask=(1<<width)-1
 for i,x in enumerate(a):
  x&=mask;r=1<<i
  while x:
   t=x&-x
   if t not in B:B[t]=(x,r);break
   v,s=B[t];x^=v;r^=s
 print('truth rank',width,len(B))
 for affine in (False,True):
  masks=[]
  for j in range(8):
   p={};ans=0
   for i,x in enumerate(a):
    v=((x&mask)<<2)|(int(affine)<<1)|(i>>j&1)
    while v>1:
     t=v.bit_length()
     if t not in p:p[t]=v;break
     v^=p[t]
    if v==1:break
   else:
    for t in sorted(p):
     if ((ans|1)&p[t]).bit_count()%2:ans|=1<<(t-1)
    assert all((((x<<1|1)&(ans>>1)).bit_count()%2)==(i>>j&1) for i,x in enumerate(a))
    masks.append((j,hex(ans>>1)))
  print('affine allowed',affine,len(masks),masks if width<=264 else '')

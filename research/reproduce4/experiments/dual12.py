exec(open('experiments/verify10.py').read().split('R={};G={}')[0].replace('check10.so','check12.so'))
for n,w in [(2048,2048),(1272,1280)]:
 d=n+w+8129
 p={}
 for i in range(d+31,-1,-1):
  x=N(hashlib.shake_128(b'K12'+raw(i,4)).digest(n//8))
  y=N(trace(x if n==2048 else x|(134<<1272),8)[1024:])%(1<<w)
  z=x%(1<<64)|((y%(1<<64))<<64)
  a=0
  for j in range(127):
   if z>>j&1:a|=(z>>(j+1))<<(j*(255-j)//2)
  add(p,1|(a<<1)|(x<<8129)|(y<<(8129+n)))
 print(n,len(p),d)
 assert len(p)==d

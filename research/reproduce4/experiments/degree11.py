exec(open('experiments/verify10.py').read().split('R={};G={}')[0].replace('check10.so','check11.so'))
def examine(name,a,n,w):
 print(name,n,w)
 for i in range(n):
  for j in range(1<<n):
   if j&(1<<i):a[j]^=a[j^(1<<i)]
 print('sha',hashlib.sha256(b''.join(raw(v,w//8) for v in a)).hexdigest())
 P={};seen=0;first=0
 for d in range(n,-1,-1):
  old=seen
  for i,v in enumerate(a):
   if i.bit_count()==d:
    seen|=v
    if len(P)<w:add(P,v)
  while first<w and 1<<first in P:first+=1
  print('degree, coordinates, cumulative rank, leading independent bits',d,(seen^old).bit_count(),len(P),first)
  if first==w:break
for n in [8,16]:
 examine('hash',[H(raw(i,n//8),480) for i in range(1<<n)],n,3840)
for name,f in [('forward',lambda i:real(i,8)),('inverse',back)]:
 examine(name,[f(i) for i in range(65536)],16,2048)

import sys,hashlib,subprocess
assert sys.byteorder=='little'
n=4*(4200*256+3400*159)
data=hashlib.shake_256(b'KGMAS 06 graph rank disjoint witnesses').digest(n)
raw=subprocess.check_output([sys.argv[1]],input=data)
print('hashes',hashlib.sha256(data).hexdigest(),hashlib.sha256(raw).hexdigest())
assert len(raw)==4*(4200+3400)*256
i=j=0
for size,num in [(256,4200),(159,3400)]:
 seen=set()
 for group in range(4):
  p={}
  for k in range(num):
   m=int.from_bytes(data[i:i+size],'little')
   assert m not in seen
   seen.add(m)
   y=int.from_bytes(raw[j:j+256],'little')
   i+=size;j+=256
   x=1+(m<<1)+(y<<(8*size+1))
   while x:
    v=x.bit_length()
    if v not in p:p[v]=x;break
    x^=p[v]
  print('input bytes, group, augmented rank',size,group,len(p))
  assert len(p)==2049+8*size

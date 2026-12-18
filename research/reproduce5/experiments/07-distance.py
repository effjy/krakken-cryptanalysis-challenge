import sys,hashlib,subprocess
assert sys.byteorder=='little'
data=hashlib.shake_256(b'KGMAS 06 graph rank disjoint witnesses').digest(4*(4200*256+3400*159))
raw=subprocess.check_output([sys.argv[1]],input=data)
print('hashes',hashlib.sha256(data).hexdigest(),hashlib.sha256(raw).hexdigest())
assert hashlib.sha256(raw).hexdigest()=='8dddcd99d3f31b1630191d0287db5beecea02a405384e258e6526c53ea4bce0c'
i=j=0
tables=bytearray()
for size,n in [(256,4200),(159,3400)]:
 seen=set()
 width=size*8+2049
 for group in range(4):
  rows=[]
  for k in range(n):
   m=data[i:i+size]
   assert m not in seen
   seen.add(m)
   rows.append((int.from_bytes(m+raw[j:j+256],'little')<<1)|1)
   i+=size;j+=256
  piv={};checks=[]
  for k,x in enumerate(rows):
   a=(x<<n)|(1<<k)
   while a.bit_length()>n:
    b=a.bit_length()
    if b not in piv:
     piv[b]=a
     break
    a^=piv[b]
   else:checks.append(a)
  assert len(piv)==width and len(checks)==n-width
  cols=[0]*n
  for l,a in enumerate(checks):
   test=0
   for k,x in enumerate(rows):
    if a>>k&1:test^=x;cols[k]|=1<<l
   assert test==0
  tables.extend(b''.join(x.to_bytes(16,'little') for x in cols))
  print('input bytes, group, rank, dependencies',size,group,len(piv),len(checks))
assert i==len(data) and j==len(raw)
print('syndrome table hash',hashlib.sha256(tables).hexdigest())
subprocess.run([sys.argv[2]],input=tables,check=True)

exec(open('experiments/base08.py').read().replace("check08.so","check10.so"))
def calc(m):
 out=c.create_string_buffer(480)
 lib.krakken_hash_scalar(out,480,m,len(m))
 return N(out.raw)
def forward(a):
 for i in range(16):
  for j in range(65536):
   if j>>i&1:a[j]^=a[j^(1<<i)]
def rank(vs):
 P={}
 for x in vs:
  while x:
   i=x.bit_length()
   if i not in P:P[i]=x;break
   x^=P[i]
 return len(P)
a=[calc(raw(i,2)) for i in range(65536)]
print('raw dimensions',len(set(a)),len(set(z%(1<<256) for z in a)),flush=True)
for i in range(0,65536,257):
 x=i^(6<<16)^(128<<1272)
 for j in range(3):
  x=N(trace(x,8)[1024:])
  assert (a[i]>>(1280*j)^x)%(1<<1280)==0
forward(a)
print('ANF checksum',hashlib.sha256(b''.join(raw(t,480) for t in a)).hexdigest(),flush=True)
for width,start in [(256,13),(1280,12),(2560,11),(3840,11)]:
 v=[z%(1<<width) for i,z in enumerate(a) if i.bit_count()>=start]
 print('width threshold rows rank',width,start,len(v),rank(v),flush=True)
for j in range(3):
 v=[(z>>(1280*j))%(1<<1280) for z in a]
 seen=0
 for k in (16,15,14,13,12):
  old=seen
  for i in range(65536):
   if i.bit_count()==k:seen|=v[i]
  print(j,k,seen.bit_count()-old.bit_count())
forward(a)
assert all(a[i]==calc(raw(i,2)) for i in [1,2,13,2345,65535])

import hashlib,itertools,sys,subprocess
assert sys.byteorder=='little'
raw=subprocess.check_output([sys.argv[1]])
print('stream',hashlib.sha256(raw).hexdigest())
assert len(raw)==3328*256
a=[int.from_bytes(raw[i:i+256],'little') for i in range(0,len(raw),256)]
def transpose(a):
 return [sum(((v>>j)&1)<<i for i,v in enumerate(a)) for j in range(2048)]
def add(d,x):
 while x:
  i=x.bit_length()
  if i not in d:
   d[i]=x
   return True
  x^=d[i]
 return False
L=transpose(a[:1280])
B=transpose(a[1280:])
for mat in (L,B):
 d={}
 for x in mat:add(d,x)
 print('rank',len(d))
pairs=[[64*(8*(i//4)+i%4+4*k)+j for k in range(2) for j in range(64)] for i in range(16)]
def extend(d,i):
 c=d.copy()
 if all(add(c,L[j]) for j in pairs[i]):return c
d={}
for i in range(10):
 d=extend(d,i)
 assert d is not None
print('first ten pair rank',len(d))
visible={i for i in range(32) if 7*i%32>=20}
assert not visible & {i^2 for i in visible}
hidden=sorted(set(range(32))-visible-{i^2 for i in visible})
print('visible',sorted(visible),'hidden',hidden)
d={}
for j,x in enumerate(B):
 if j//64 not in hidden:assert add(d,x)
for i in [13,15]:
 for j in pairs[i]:assert add(d,1<<j)
print('last joint rank',len(d))
comb=itertools.combinations
cert=set()
for k in range(1,5):
 deficient=[]
 covered={q for z in cert for q in comb(z,k)}
 for t in comb(range(16),k):
  if t in covered:continue
  d={}
  for i in t:
   d=extend(d,i)
   if d is None:break
  if d is None:
   b={}
   for i in t:
    for j in pairs[i]:add(b,L[j])
   deficient.append((t,len(b)))
   continue
  g=list(t)
  for i in range(16):
   if i in t:continue
   e=extend(d,i)
   if e is not None:g.append(i);d=e
   if len(g)==10:break
  z=tuple(sorted(g))
  cert.add(z)
  covered.update(comb(z,k))
 print('independent',k,len(covered),'deficient',deficient)
 assert len(covered)+len(deficient)==len(list(comb(range(16),k)))

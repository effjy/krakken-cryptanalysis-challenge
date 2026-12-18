import itertools,collections
exec(open('experiments/check04.py').read().split('for j in range(2048):')[0].replace('check04.so','check05.so'))
def cells(w):
 a=raw(w)
 return {k:(a[k],a[k^36]) for k in range(256) if not k&32 and (a[k] or a[k^36])}
def inp(v,y,j):
 t=0
 for i in range(3):
  word=(v>>(16*i))&65535
  word=((word<<(8*j))|(word>>(64-8*j)))%(1<<64)
  t|=word<<(64*(4*(i+1)+y))
 return apply(t,'theta_scalar')
def enum(y,m):
 cols=[L(inp(1<<i,y,0)) for i in range(48)]
 keys=sorted(set().union(*(cells(w) for w in cols)))
 hist=collections.Counter();found=set()
 for subset in itertools.combinations(keys,m):
  mask=sum(255<<(8*j) for k in subset for j in [k,k^36])
  P={};space=[0]
  for i,col in enumerate(cols):
   a=1<<i;w=col&~mask
   while w:
    t=w.bit_length()
    if t not in P:P[t]=(w,a);break
    b,c0=P[t];w^=b;a^=c0
   else:space+=[h^a for h in space]
  hist[len(space).bit_length()-1]+=1
  found.update(space[1:])
 print('enumeration',y,m,len(keys),sorted(hist.items()),len(found))
 return {inp(v,y,j) for v in found for j in range(8)}
def shape(d):
 b=raw(d).rstrip(b'\0')
 return len(cells(L(d))),len(b),b[-1]
D=enum(1,5)
print('distinct',len(D))
print('counts',sorted(collections.Counter(shape(d)[:2] for d in D).items()))
print('unequal',sorted(collections.Counter(shape(d)[:2] for d in D if shape(d)[2]==6).items()))
for d in D:
 assert L(d)==apply(d,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar')
 assert shape(d)[0] in [4,5] and d>>1280==0
import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
def cost(d):
 return sum(1+(p!=q and not any(S[i]^S[i^p^q]==q for i in range(256))) for p,q in cells(L(d)).values())
print('minimum local costs by length',sorted(collections.Counter((shape(d)[1],cost(d)) for d in D if cost(d)<=6).items()))
print('unequal cost',[(shape(d),cost(d)) for d in sorted(D) if shape(d)[2]==6])
for y in range(4):
 print('unit',y,sorted(collections.Counter(len(cells(L(inp(v,y,0)))) for v in range(1,256)).items()))
short=set()
for v in range(1,65536):
 if len(cells(L(inp(v,1,0))))<=7:
  short.update(inp(v,1,j) for j in range(8))
print('short',len(short),sorted(collections.Counter(shape(d) for d in short).items()))
print('short cost',sorted(collections.Counter((shape(d)[0],cost(d)) for d in short).items()))
def witness(d,n):
 pairs=cells(L(d));target=0
 def project(v):
  a=raw(L(v))
  return N(bytes(a[k]^a[k^36] for k in pairs))
 for i,(p,q) in enumerate(pairs.values()):
  chosen=next((u for u in range(256) if S[u]^S[u^p^q]==q),0)
  target+=chosen<<(8*i)
 pad=6<<(8*n)|128<<1272
 P={}
 for i in range(8*n):
  t=project(1<<i);b=1<<i
  while t:
   k=t.bit_length()
   if k not in P:P[k]=(t,b);break
   r,s=P[k];t^=r;b^=s
 assert len(P)==8*len(pairs)
 b=0;t=target^project(pad)
 while t:
  r,s=P[t.bit_length()];t^=r;b^=s
 names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar']
 z=apply(b^pad,*names)^apply(b^pad^d,*names)
 assert sum(bool(v) for v in raw(z))==cost(d)
 print('witness',n,'cells',len(pairs),'operations',cost(d),'rank',len(P),'base',hex(b),'xor',hex(d))
for n,t in [(122,6),(153,5)]:
 witness(min(d for d in D if shape(d)[1]==n and cost(d)==t),n)
for d in sorted(short):
 assert L(d)==apply(d,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar')
with open('evidence/list05.txt','w') as out:
 for d in sorted(short|D):print(*shape(d),cost(d),hex(d),file=out)

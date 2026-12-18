exec(open('experiments/base08.py').read().replace('check08.so','activity11.so'))
import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
opts=collections.defaultdict(list)
for t,u in it.product(range(1,256),range(256)):
 q=S[u]^S[u^t];opts[t^q,q].append(u)
def details(w):
 a=raw(w);K=keys(w)
 Q={k:opts[a[k],a[k^36]] for k in K if opts[a[k],a[k^36]]}
 return (sum(map(bool,a)),len(K),len(K)+sum(a[k]!=a[k^36] for k in K)-len(Q)),Q
def counts(w):return details(w)[0]
def mask(w):return sum(1<<k for k in keys(w))
def rows(y,s,lim):
 cols=[post(row(y,1<<((i-8)%64))) for i in range(8*s)]
 ks=keys(__import__('functools').reduce(int.__or__,cols))
 vals={}
 for sub in it.combinations(ks,lim):
  bits=sum(255<<(8*j) for i in sub for j in [i,i^36])
  p={};space=[0]
  for col in cols:
   v=col;w=v&~bits
   while w:
    t=w.bit_length()
    if t not in p:p[t]=v;break
    v^=p[t];w=v&~bits
   else:space.extend([a^v for a in space])
  for a in space[1:]:vals[a]=1
 return list(vals)
def shift(w,j):
 a=raw(w);return N(b''.join(a[i+8-j:i+8]+a[i:i+8-j] for i in range(0,256,8)))
for y in range(4):
 cap=4 if y==1 else 6
 vals=rows(y,4,cap)
 print('single',y,len(vals),min([counts(v)[2] for v in vals],default=99))
 for j in range(1,5):
  a=collections.defaultdict(list);b=collections.defaultdict(list)
  for v in vals:
   a[mask(v)].append(v)
   w=shift(v,j);b[mask(w)].append(w)
  pairs=[counts(u^v)[2] for k in a for h in b if (k|h).bit_count()<=cap for u in a[k] for v in b[h]]
  print('shift',j,len(pairs),min(pairs,default=99))
def solve(d,n,m):
 w=L(d)
 (nb,nc,no),Q=details(w)
 def proj(a):
  b=raw(L(a))
  return N(bytes(b[k]^b[k^36] for k in Q))
 p={}
 for i in range(8*n):
  t=proj(1<<i);u=1<<i
  while t:
   k=t.bit_length()
   if k not in p:p[k]=(t,u);break
   v,b=p[k];t^=v;u^=b
 pad=lambda l:(6<<(8*l))^(128<<1272)
 for tgt in it.product(*Q.values()):
  t=N(bytes(tgt))^proj(pad(n));b=0
  while t and t.bit_length() in p:
   v,h=p[t.bit_length()];t^=v;b^=h
  if t:continue
  a=b^pad(n);a2=a^d
  assert a2^pad(m)<1<<(8*m)
  names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar']
  z=apply(a,*names)^apply(a2,*names)
  assert sum(map(bool,raw(z)))==no
  print('witness n m bytes cells ops rank variables',n,m,nb,nc,no,len(p),8*len(Q),'base',hex(b),'xor',hex(d))
  return
 print('failed',n,m,nb,nc,no,len(p))
for n,x,y,z in [(41,0x202,0,1),(57,0x5a75,1,3)]:
 solve(((x&255)+((x>>8)<<256))*((1<<(64*y))+(1<<(64*z))),n,n)

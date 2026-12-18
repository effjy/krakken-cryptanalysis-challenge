exec(open('experiments/base08.py').read().replace('check08.so','check09.so'))
def populate(s,r,k,x,j):
 w=sum(row(y,z|((k&255)^(6 if y==0 else 0))<<(8*(s-1))|r<<(8*s)|(k>>8)<<56) for y,z in enumerate(x))
 return w<<(8*j)
def witnesses():
 for s,k,x,goal in [(3,0x7b3d,[0x4c7a,0xe596,0x291e,0xfa89],24),(4,0xf17b,[0x8ab64b,0xaa5a81,0x9b293e,0x4d6d05],19),(5,0x1f4d,[0x1b3b2802,0x8199291d,0x828d7345,0x828d7345],13)]:
  for j in range(8):
   m=32*(s-1)+j
   d=theta(populate(s,3,k,x,j))
   assert d>>(8*m)==6 and score(d)==goal
   print('witness',m,goal,hex(d))
witnesses()
def columns(v):return (theta(v)<<2048)|L(v)
cols=[columns(1<<i) for i in range(8*104)]
def solve(mask,n,t):
 piv={}
 for i in range(8*n):
  w=mask&cols[i];u=1<<i
  while w:
   a=w.bit_length()
   if a not in piv:piv[a]=w,u;break
   v,h=piv[a];w^=v;u^=h
 u=6<<(8*n);w=(t^columns(u))&mask
 while w:
  a=w.bit_length()
  if a not in piv:return
  v,h=piv[a];w^=v;u^=h
 return u
def inverse_columns():
 # M^8 multiplies by 28, so remove this factor via inversion of the 8-bit table.
 def byte(x):
  for _ in range(8):x=apply(x,'tentacle_mds_scalar')
  return x
 table=[byte(x) for x in range(256)]
 for i in range(2048):
  v=1<<i
  for _ in range(7):v=apply(v,'pi_scalar')
  for _ in range(63):v=apply(v,'rho_scalar')
  w=v.bit_length()-1
  v=table.index(1<<(w%8))<<(8*(w//8))
  for _ in range(7):v=apply(v,'tentacle_mds_scalar')
  u=theta(v)
  assert L(u)==1<<i
  yield u|(v<<2048)
inverse=list(inverse_columns())
def reverse(K,m,t,slice_mask):
 mask=((1<<2048)-(1<<(8*m)))|(slice_mask<<2048)
 p={}
 for k in K:
  for a in (k,k^36):
   for i in range(8):add(p,inverse[a*8+i]&mask)
 return not add(p,(t<<2048)|(6<<(8*m)))
count=collections.Counter()
def extend(line):
 fields=line.split();z=int(fields[1]);k=int(fields[3],16);x=[int(h,16) for h in fields[7:]]
 for j in range(8):
  t=populate(4,3,k,x,j)
  K=keys(post(t));assert len(K)==z
  mask=((1<<2048)-1)|((sum(255<<(64*i+8*j) for i in range(32)))<<2048)
  def slots(k):return (255<<(8*k))|(255<<(8*(k^36)))
  for c0 in K:mask^=slots(c0)
  for e in ([None] if z==18 else [q for q in range(256) if not q&32 and q not in K]):
   d=solve(mask if e is None else mask^slots(e),96+j,t<<2048)
   count[z]+=1
   assert reverse(K+([] if e is None else [e]),96+j,t,mask>>2048)==(d is not None)
   assert d is None
   if d is not None:
    assert score(d)<=18 and d>>(8*(96+j))==6
    print('success',96+j,score(d),hex(d),flush=True)
    break
for s in (3,4,5):
 for r in (3,131):
  lines=[l for l in open(f'evidence/slice09-{s}-{r}.txt') if l.startswith('candidate')]
  print('branch',s,r,len(lines))
  if s==4 and r==3:
   for l in lines:extend(l)
  elif s==5:assert all(int(l.split()[1])>=13 for l in lines)
  else:assert not lines
print('both directions excluded',count)

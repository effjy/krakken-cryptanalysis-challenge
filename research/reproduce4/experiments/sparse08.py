exec(open('experiments/base08.py').read())
# for a fixed slice, represent rows by packed T
def inverse(z):
 x=row(0,z)
 for _ in range(7):x=apply(x,'tentacle_mds_scalar')
 return N(raw(x)[::32])
def solve(p,v):
 x=0
 while v:
  t=v.bit_length()
  if t not in p:return None
  b,c=p[t];v^=b;x^=c
 return x
def unscale(b):
 x=b
 for _ in range(254):
  x=(x<<4)^(x<<3)^(x<<2)
  for j in range(11,7,-1):
   if x>>j&1:x^=285<<(j-8)
 return x
cols=[inverse(unscale(1<<(i%8))<<(8*(i//8))) for i in range(64)]
def scores(y):
 return [keys(post(row(y,v)))[0] for v in cols]
S=[scores(y) for y in range(4)]
def cost(y,z):return len({S[y][j] for j in range(64) if z>>j&1})
def eqs(indices,extract):
 p={}
 for i in indices:
  u=cols[i]|((1<<i)<<64)
  v=extract(u)
  while v:
   j=v.bit_length()
   if j not in p:p[j]=(v,u);break
   b,d=p[j];v^=b;u^=d
  else:return None
 return p
def last(x):return (x>>40&0xffffff)|((x&255)<<24)|((x>>32&255)<<32)
def forms(y,n):
 for sub in it.combinations(set(S[y]),n):
  indices=[i for i in range(64) if S[y][i] in sub]
  yield eqs(indices,last)
base=collections.defaultdict(list)
for a,b in it.combinations(range(8),2):
 p=eqs(list(range(8*a,8*a+8))+list(range(8*b,8*b+8)),lambda x:x>>40&65535)
 for t in range(1,256):
  v=solve(p,t);base[v>>40&0xffffff].append(v)
assert max(map(len,base.values()))==2 and all(k&255 for k in base)
assert all(apply(row(0,v),'tentacle_mds_scalar')==row(0,1<<j) for j,v in enumerate(cols))
print('base',len(base),'one-cell',sum(cost(1,v>>64)==1 for g in base.values() for v in g))
# remaining row y=1 if 3 other rows each at most two, else remaining y non-1 with cost at most three
for y in range(4):
 systems=list(forms(y,2 if y==1 else 3))
 assert None not in systems
 hits=set()
 for k,choices in base.items():
  if any(not any(cost(j,v>>64)<=(1 if j==1 else 2) for v in choices) for j in range(4) if j!=y):continue
  for v in choices: # odd number of choices from same set of size <=2 XOR to one of them
   for h in range(2):
    goal=k|(((k>>16)^(v&255))<<24)|(((v>>32^k*2^h)&255)<<32)
    for mat in systems:
     r=solve(mat,goal)
     if r:hits.add((k,hex(v),hex(r)))
     assert r is None
 print('remaining',y,len(systems),len(hits),list(hits)[:2])

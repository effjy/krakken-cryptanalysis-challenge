import collections,hashlib,subprocess,sys
assert sys.byteorder=='little'
raw=subprocess.check_output([sys.argv[1]])
assert len(raw)==2048*256
print('L',hashlib.sha256(raw).hexdigest())
cols=[int.from_bytes(raw[j:j+256],'little') for j in range(0,len(raw),256)]
pairs=[(8*(8*p+y)+j,8*(8*p+y+4)+(j^4)) for p in range(4) for y in range(4) for j in range(8)]
assert sorted(x for pair in pairs for x in pair)==list(range(256))
def support(i,k):
 x=0
 for j in range(8):
  if k&(1<<j):x^=cols[i*8+j]
 b=x.to_bytes(256,'little')
 return tuple(j for j,(u,v) in enumerate(pairs) if b[u] or b[v])
pop=collections.Counter(support(i,k) for i in range(159) for k in range(1,256))
print('directions, distinct supports',sum(pop.values()),len(pop))
print('cells min,max',min(map(len,pop)),max(map(len,pop)))
rows=[sum(((x>>j)&1)<<i for i,x in enumerate(cols[:1272])) for j in range(2048)]
def rank(t):
 p={}
 for l in t:
  for byte in pairs[l]:
   for j in range(8):
    x=rows[8*byte+j]
    while x:
     v=x.bit_length()
     if v not in p:
      p[v]=x
      break
     x^=p[v]
 return len(p)
upper=[]
for i in range(159):
 union=set().union(*(support(i,1<<j) for j in range(8)))
 upper.append(rank(sorted(union)))
print('largest union rank',max(upper))
best=0
for i in sorted(range(159),key=lambda i:-upper[i]):
 if upper[i]<=best:break
 seen=set()
 for k in sorted(range(1,256),key=lambda k:-len(support(i,k))):
  t=support(i,k)
  if 16*len(t)<=best or upper[i]<=best:break
  if t in seen:continue
  seen.add(t)
  r=rank(t)
  if r>best:
   best=r
   print('record rank, byte, XOR, cells',r,i,k,len(t))
print('maximum rank',best,'minimum free bits',1272-best)
print('unrestricted maximum cells',max(len(support(i,k)) for i in range(256) for k in range(1,256)))

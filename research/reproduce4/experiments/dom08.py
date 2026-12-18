exec(open('experiments/base08.py').read())
def candidates(y,s,limit):
 cols=[post(row(y,1<<i)) for i in range(8*s)]
 rhs=post(row(y,6<<(8*s)))
 keys0=keys(__import__('functools').reduce(int.__or__,cols,rhs))
 found={}
 for sub in it.combinations(keys0,limit):
  mask=sum(255<<(8*j) for k in sub for j in [k,k^36])
  P={};space=[0]
  for i,z in enumerate(cols+[rhs]):
   v=z&~mask;a=1<<i
   while v:
    t=v.bit_length()
    if t not in P:P[t]=v,a;break
    w,b=P[t];a^=b;v^=w
   else:
    if i<len(cols):space.extend([b^a for b in space])
    else:
     for b in space:
      x=(b^a)^(1<<i)
      if x not in found:found[x]=len(keys(post(row(y,x|(6<<i)))))
 print('support',s,y,len(keys0),limit,len(found),collections.Counter(found.values()),flush=True)
 return found
for s in (3,4):
 limits=([7,5,7,7] if s==3 else [6,4,6,6])
 D=[]
 for y in range(4):
  D.append({})
  for x,z in candidates(y,s,limits[y]).items():
   k=x&255,x>>(8*s-8)
   D[y][k]=min(D[y].get(k,(99,0)),(z,x))
 for i,j in it.combinations(range(4),2):
  for h in range(2):
   print('pair',s,i,j,h,min(((z+D[j][k][0],hex(x),hex(D[j][k][1])) for (a,b),(z,x) in D[i].items() for k in [(a,b^(12 if j==3 else 0)^h)] if k in D[j]),default=None),flush=True)

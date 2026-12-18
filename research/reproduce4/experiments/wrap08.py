exec(open('experiments/base08.py').read())
def candidates(y,s,limit):
 cols=[post(row(y,1<<i)) for i in range(8*s)]+[post(row(y,1<<(56+i))) for i in range(8)]
 rhs=post(row(y,131<<(8*s)))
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
      if x not in found:found[x]=len(keys(post(row(y,((x%(1<<(8*s)))|(131<<(8*s))|((x>>(8*s))<<56))))))
 print('support',s,y,len(keys0),limit,len(found),collections.Counter(found.values()),flush=True)
 return found
for s in (3,4,5):
 limits={3:[6,4,6,6],4:[5,3,5,5],5:[3,2,3,3]}[s]
 best=[sum(limits)+4]*65536
 for y in range(4):
  D=[limits[y]+1]*65536
  for x,z in candidates(y,s,limits[y]).items():
   k=(x>>(8*s-8))^(6 if not y else 0)
   D[k]=min(D[k],z)
  best=[a+b for a,b in zip(best,D)]
 print('relaxed',s,min(best)-sum(limits)-4)

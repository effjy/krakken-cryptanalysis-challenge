exec(open('experiments/rows12.py').read().split('\nfor y in [')[0])
exec(open('experiments/min10.py').read().split('\n',1)[1].split('def combine')[0])
caps=[5,3,5,5]
def key(t,y):
 return tuple(N(raw(t)[32*j+8*y:32*j+8*y+8]) for j in (7,3))
def canon(t,y):
 return min(key(shift(t,i),y) for i in range(8))
scores=[]
for y,cap in enumerate(caps):
 vals=rows(y,5,cap)
 # rotate masks with byte index k -> k+j mod 8 per word
 base=collections.defaultdict(list)
 for v in vals:base[mask(v)].append(v)
 def rot(a,j):
  m=((1<<j)-1)*int.from_bytes(bytes([1])*256,'little')
  return ((a<<j)&~m)|((a>>(8-j))&m)
 best={}
 hist=collections.Counter()
 def test(v):
  score=counts(v)[2]
  if score<=cap:
   t=pre(v);assert post(t)==v
   k=canon(t,y)
   best[k]=min(best.get(k,100),score)
   hist[score]+=1
 for v in vals:test(v)
 pairs={}
 for j in range(1,8):
  a2={rot(b,j):b for b in base}
  pairs[j]=[(a,a2[b]) for a in base for b in a2 if (a|b).bit_count()<=cap]
  if j<=4:
   for a,b in pairs[j]:
    for u,v in it.product(base[a],base[b]):
     z=shift(v,j);assert mask(z)==rot(b,j)
     test(u^z)
 print(y,len(vals),hist,[len(p) for p in pairs.values()])
 for i,j in it.combinations(range(1,8),2):
  for a,b in pairs[i]:
   for d,c in pairs[j]:
    if a==d:assert (a|rot(b,i)|rot(c,j)).bit_count()>cap
 scores.append(best)
def lower(k):return [s.get(k,c+1) for s,c in zip(scores,caps)]
K=set().union(*scores)
print('endpoints',len(K),'zero',lower((0,0)))
print('hist nonzero',collections.Counter(sum(lower(k)) for k in K if k!=(0,0)))
for k in sorted(K):
 if sum(lower(k))<=20:print('low',k,lower(k))

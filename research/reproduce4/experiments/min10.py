exec(open('experiments/slice10.py').read().split('\nfor y in range(4):')[0])
import functools
def pre(w):
 for _ in range(7):w=apply(w,'pi_scalar')
 for _ in range(63):w=apply(w,'rho_scalar')
 return N(bytes(scale[v] for v in raw(apply(w,*(['tentacle_mds_scalar']*7)))))
scale=[0]*256
for a in range(256):scale[apply(a,*(['tentacle_mds_scalar']*8))]=a
def combine(vs,lim,js):
 # all subsets using one value per slice in js
 buckets=[]
 for j in js:
  d=collections.defaultdict(list)
  for w in vs[j]:
   z=shift(w,j)
   if len(keys(z))<=lim:d[mask(z)].append(z)
  buckets.append(d)
 pairs={}
 for x,y in it.combinations(range(len(js)),2):
  pairs[x,y]=[(p,q) for p in buckets[x] for q in buckets[y] if (p|q).bit_count()<=lim]
 for i,j in it.combinations(range(len(js)),2):
  for p,q in pairs[i,j]:
   for k in range(j+1,len(js)):
    assert not any((p|q|r).bit_count()<=lim for r in buckets[k])
 for b in buckets:
  for vals in b.values():yield from vals
 for (x,y),pq in pairs.items():
  for p,q in pq:
   for a,b in it.product(buckets[x][p],buckets[y][q]):yield a^b
def low(y):
 lim=4 if y==1 else 6
 vals=rows(y,4,lim)
 print('row',y,'single',len(vals))
 keep=[]
 # only test pairs at relative shifts 1..4
 both=[]
 for j in range(1,5):
  d=collections.defaultdict(list)
  for w in vals:d[mask(w)].append(w)
  e=collections.defaultdict(list)
  for w in vals:
   z=shift(w,j);e[mask(z)].append(z)
  for a,b in it.product(d,e):
   if (a|b).bit_count()<=lim:
    assert j==1
    both.extend(u^v for u,v in it.product(d[a],e[b]))
 print('pairs',len(both))
 for v in vals+both:
  if counts(v)[2]<=lim:
   t=pre(v)
   assert post(t)==v
   assert counts(v)[2]==lim
   keep.append(t)
 print('low cost',len(keep))
 return keep
v1=low(1)
for y in (0,2,3):
 vs=low(y)
 def ends(t,y):return tuple(raw(t)[8*i+8*y:8*i+8*y+8] for i in (0,12))
 for a,b in it.product(v1,vs):
  for j in range(8):
   assert ends(a,1)!=ends(shift(b,j),y)
# one row T1
for y in range(4):
 arr=[post(row(y,x<<8)) for x in range(1,256)]
 for j in range(1,5):
  e=[shift(v,j) for v in arr]
  mm=[mask(v) for v in e]
  cand=[a^b for a in arr for m in [mask(a)] for b,q in zip(e,mm) if (m|q).bit_count()<=10]
  print('T1',y,j,len(cand),min([counts(v)[2] for v in cand],default=99))
  assert not cand or j==1 and min(counts(v)[2] for v in cand)>=11
 assert min(counts(a)[2] for a in arr)>=11
for y in range(4):
 def slice0(b):return [post(row(y,(a<<8)|(b<<16))) for a in range(256) if a or b]
 first=slice0(0)
 choices=[sum((slice0(x) for x in range(0,256,2)),[]),first+slice0(1)]+[first]*6
 hist=collections.Counter(counts(v)[2] for v in combine(choices,7,range(8)))
 print('121',y,sorted(hist.items()))
 assert not hist or min(hist)>=8

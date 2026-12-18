exec(open('experiments/rows12.py').read().split('\nfor y in [')[0])
def affine(y,a,b,lim):
 cols=[post(row(y,1<<i)) for i in range(24)]
 base=post(row(y,(a<<56)|(b<<24)))
 ks=keys(__import__('functools').reduce(int.__or__,cols,base))
 vals=set()
 for sub in it.combinations(ks,lim):
  bits=sum(255<<(8*j) for i in sub for j in [i,i^36])
  p={};space=[0]
  for col in cols+[base]:
   v=col
   while v&~bits:
    t=(v&~bits).bit_length()
    if t not in p:p[t]=v;break
    v^=p[t]
   else:
    if col==base:vals.update(q^v for q in space)
    else:space.extend([q^v for q in space])
 return vals
for a,b in [(129,19),(213,234)]:
 for y,cap in [(1,4),(0,6)]:
  vs=affine(y,a,b,cap)
  print(a,b,y,len(vs),collections.Counter(counts(v)[2] for v in vs))
  if not vs:continue
  # Three interior columns on all other offsets
  exec(open('experiments/slice10.py').read().split('\nfor y in range(4):')[0].split('\n',1)[1],globals())
  inside=rows(y,3,cap)
  print('interior',len(inside))
  ms=set(map(mask,vs))
  for j in range(1,8):
   bs={mask(shift(v,j)) for v in inside}
   print(j,sum((x|z).bit_count()<=cap for x in ms for z in bs))

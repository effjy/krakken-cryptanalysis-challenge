exec(open('experiments/activity10.py').read().split('for y in range(4):')[0])
def rows(y,s,lim):
 cols=[post(row(y,1<<i)) for i in range(8*s)]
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
 lim=4 if y==1 else 6
 vals=rows(y,4,lim)
 print('row',y,len(vals),collections.Counter(len(keys(v)) for v in vals),min([counts(v)[2] for v in vals],default=99))
 masks=set(map(mask,vals))
 print('masks',len(masks))
 for j in range(1,5):
  bb=set(mask(shift(v,j)) for v in vals)
  print(j,collections.Counter((a|b).bit_count() for a in masks for b in bb if (a|b).bit_count()<=lim))
for s in (1,2,3):
 for y in range(4):
  vals=rows(y,s,[0,8,7,6][s] if y!=1 else [0,7,6,5][s])
  print('smaller',s,y,len(vals),min([counts(v)[-1] for v in vals],default=99))

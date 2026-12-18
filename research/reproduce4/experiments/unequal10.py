exec(open('experiments/slice10.py').read().split('\nfor y in range(4):')[0])
for y in range(4):
 vals=rows(y,3,5 if y==1 else 6)
 print('row',y,len(vals),min(counts(v)[2] for v in vals))
 for j in range(1,5):
  m=set(map(mask,vals));m2={mask(shift(a,j)) for a in vals}
  print('min union',j,min((a|b).bit_count() for a in m for b in m2))
for y in range(4):
 vals=[post(row(y,x<<8)) for x in range(1,256)]
 by=[]
 for j in range(8):
  d=collections.defaultdict(list)
  for x,v in enumerate(vals,1):
   w=shift(v,j)
   if mask(w).bit_count()<=11:d[mask(w)].append((x,w))
  by.append(d)
 data=collections.Counter()
 def rec(pos,used,bits,w,n):
  if n:
   data[n]+=1
   r=(bits>>1)|((bits&1)<<63)
   if counts(w)[2]<=11:
    if raw(r,8).rstrip(b'\0')[-1]==6:print('exception',y,n,hex(bits),counts(w))
  for i in range(pos,8):
   for a,b in by[i].items():
    if (a|used).bit_count()<=11:
     for x,v in b:rec(i+1,a|used,bits|(x<<(8*i)),w^v,n+1)
 rec(0,0,0,0,0)
 print('one row',y,data)

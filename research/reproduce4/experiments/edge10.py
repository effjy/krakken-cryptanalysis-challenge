exec(open('experiments/activity10.py').read().split('for y in range(4):')[0])
for j in (0,1):
 best=(99,)
 co=collections.Counter()
 for a in range(256):
  for b in (range(2,256,2) if j==0 else [1]):
   w=post(row(1,(a<<8)|(b<<16)))
   if len(keys(w))<=8:
    co[counts(w)[2]]+=1
    best=min(best,(counts(w)[2],a,b,counts(w)))
 print(j,best,co)

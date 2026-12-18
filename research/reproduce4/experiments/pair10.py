exec(open('experiments/opt10.py').read().split('\nD=[')[0])
for y in range(4):
 vals=[post(row(y,x)) for x in range(1,256)]
 print('single',y,min(counts(v)[2] for v in vals))
 for j in range(1,5):
  e={mask(post(row(y,x)<<(8*j))) for x in range(1,256)}
  print(j,min((a|b).bit_count() for a in map(mask,vals) for b in e))
for i,j in it.combinations(range(4),2):
 dirs=[x*((1<<(64*i))+(1<<(64*j))) for x in range(1,256)]
 vals=[L(d) for d in dirs]
 cap=23 if j==3 else 24
 print("single local",i,j,min(counts(v)[2] for v in vals))
 adj=[(L(d<<8),mask(L(d<<8))) for d in dirs]
 print("adj local",min((counts(v^w)[2] for v in vals for m in [mask(v)] for w,b in adj if (m|b).bit_count()<=cap),default=99))
 for s in range(1,5):
  e={mask(L(d<<(8*s))) for d in dirs}
  print('pair union',i,j,s,min((a|b).bit_count() for a in map(mask,vals) for b in e))
 for n in [8*j+1,8*j+8]:
  best=100
  for _,d in sorted((counts(w)[-1],d) for w,d in zip(vals,dirs)):
   if _>=best:break
   res=min_solve(d,n,(6<<(8*n))^(128<<1272),best)
   if res:best=res[0];ans=res
  print('witness',n,i,j,ans)

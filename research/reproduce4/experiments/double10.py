exec(open('experiments/opt10.py').read().split('\nD=[')[0])
for i,j in it.combinations(range(4),2):
 factor=(1<<(64*i))+(1<<(64*j))
 best=40
 Z={}
 for a in range(256):
  for b in range(1,256):
   d=(a|(b<<256))*factor
   w=L(d);r=counts(w)
   if r[2]<best:best=r[2];ans=d,r
   Z[mask(w)]=1
 print(i,j,best,ans[1],hex(ans[0]),len(Z),flush=True)

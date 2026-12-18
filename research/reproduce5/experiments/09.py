from fractions import Fraction as F
from itertools import product, permutations
from hashlib import sha256
import sys
K=2**256
n=100
l=sum(F(2,(2*i+1)*3**(2*i+1)) for i in range(n))
u=l+F(9,4*(2*n+1)*3**(2*n+1))
a=F(1,K)+F(1,2*K*K)
b=a+F(1,3*K*K*(K-1))
assert l//b==u//a and l/b>l//b
print('median',l//b+1)
p=lambda q:1-F(2,3)**q
for q in range(5):
 sums=[0]*5
 for f in product(range(3),repeat=4):
  hits=set(f[:q])
  for i,x in enumerate([F(v,10) for v in [4,3,2,1]]):
   sums[0]+=x*(f[i] in hits)
  sums[1]+=F(len(hits),3)
  sums[2]+=F(len(hits),len(set(f)))
  sums[3]+=F(len(set(f)),3)
  sums[4]+=int(f[0] in f[1:1+q])
 g,t,j,d,s=[F(v,81) for v in sums]
 assert g==1-(1-p(q))*(1-F(sum([4,3,2,1][:q]),10))
 assert t==p(q) and d==p(4) and s==p(min(q,3))
 print('q, generated, independent, uniform image, joint conditioned, second',q,g,t,j,t/d,s)
 for planted in (0,1):
  miss=sum(all(v//2!=(f[0]//2 if planted else 0) for v in f[planted:planted+q]) for f in permutations(range(6)))
  r=F(1)
  for i in range(q):r*=F(4-i,6-planted-i)
  assert F(miss,720)==r
print('permutation tests passed')
z=open(sys.argv[1],'rb').read()
assert len(z)==327937*32
for chunk in (z[:32*262144],z[32*262144:],z):
 print('sha256',sha256(chunk).hexdigest())
for w in [6,32]:
 count=len({z[i:i+w] for i in range(0,len(z),32)})
 print(w,count)
 assert count==327937

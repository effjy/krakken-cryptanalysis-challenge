from fractions import Fraction as Q
from math import factorial
from collections import Counter
def tails(prefix):
 if len(prefix)==8:
  yield prefix
  return
 for n in range(1,21-sum(prefix)-(7-len(prefix))):
  if prefix and prefix[-1]+n<4: continue
  yield from tails(prefix+(n,))
t=list(tails(()))
print('minimum count U',min(map(sum,t)))
h=[p for p in t if p[0]>=5 and (p[0]!=5 or p[1]>=5) and (p[0]!=6 or p[1]>=2)]
print('H counts by initial pair and total',Counter((p[:2],sum(p)) for p in h))
def negexp(x):return 1/sum(x**j/Q(factorial(j)) for j in range(50))
point=(1+Q(8*8192,8191))*negexp(Q(8))
zero=negexp(Q(565,100))
coll=10*negexp(Q(9))/(1-negexp(Q(9)))
assert point+zero+coll<Q(78,10000)
print('R15.12 error under 0.0078',float(point+zero+coll))
n=2**18
b=n*(n-1)//2
v=b*Q(1,2**32)+n*(n-1)*(n-2)*Q(1,2**48)
r=Q(28284,10000)
s=Q(14142,10000)
assert r*r<8 and s*s<2
err=(v/(v+b*b*Q(1,2**64)))**8+(r/(r+(r-1)**2))**8+(1/(1+s))**8
assert err<Q(8984,10**6)
print('R15.9 error under 0.008984',float(err))

"""Exact checks for R14 §§6,11 and G10. No historical samples required."""
from fractions import Fraction as F
from itertools import product
n=16384
for k,a,b,cap in [(1502,98,1000,3137823),(9077,5646,10000,3240361)]:
    term=(b-a)**n
    total=term
    for i in range(k):
        term,r=divmod(term*(n-i)*a,(i+1)*(b-a))
        assert not r
        total+=term
    p=F(total,b**n)
    print('binomial lower tail',k,float(p))
    assert p<F(1,300)
    print('printed decimal ceiling valid',p<=F(cap,10**9))
x=2*n*(F(749,10000)-F(1011,n))**2
import math
assert sum(x**i/math.factorial(i) for i in range(30))>300
v=F(46*954,10**6*32768)
w=F(1,4*32768)
m=F(32768*46,100*4096)
caps=[(F(3,131072)+r)**12 for r in (v/(v+F(2,1000)**2),w/(w+F(5,1000)**2),m/(m+(m-1)**2))]
print('branch caps',*[float(x) for x in caps], 'sum',float(sum(caps)))
assert sum(caps)<F(238,10**8) and max(caps)<F(2288,10**9)
s=1
seen=set()
for _ in range(4095):
    seen.add(s)
    s<<=1
    if s>=4096:s^=0x1053
assert s==1 and len(seen)==4095
print('field cycle',len(seen))
# Every binary labeling of 3 bits, every affine slice given by up to two masks.
sign=lambda i:1-2*(i.bit_count()%2)
cases=0
for label in range(256):
    f=[sign(label & (1<<i)) for i in range(8)]
    W=[sum(f[i]*sign(i&u) for i in range(8)) for u in range(8)]
    for u,v in product(range(8),repeat=2):
        if not u or not v or u==v:continue
        for a,b in product((1,-1),repeat=2):
            A=[i for i in range(8) if sign(i&u)==a and sign(i&v)==b]
            for t in range(8):
                assert 4*sum(f[i]*sign(i&t) for i in A)==W[t]+a*W[t^u]+b*W[t^v]+a*b*W[t^u^v]
                cases+=1
print('affine identities',cases)

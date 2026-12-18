exec(open('experiments/composition07.py').read().split('def invfirst')[0])
from functools import reduce
def code(j):
 return [reduce(int.__xor__,(P[j*8+b] for b in range(8) if t>>b&1),0) for t in range(256)]
dd=[[S[i]^S[i^d] for i in range(256)] for d in range(1,256)]
best=(0,)
for i in range(256):
 if i&32:continue
 T=code(i^36)
 masses=sorted([256]+[max(collections.Counter(T[x] for x in row).values()) for row in dd],reverse=True)
 if i==0:bound=0
 bound=max(bound,2*(sum(masses[:127])+256))
 m=max((n,d,v) for d,row in enumerate(dd,1) for v,n in collections.Counter(T[x] for x in row).items())
 best=max(best,(*m,i))
print('max',best)
print('bound',bound)
assert bound<48*256
_,d,v,i=best
a=0
for b in range(256):
 x=(b<<(8*(i^36)))|(b<<(8*i))
 y=x^(d<<(8*i))^(d<<(8*(i^36)))
 a+=(projection(apply(x,'chi_scalar'))^projection(apply(y,'chi_scalar')))==v
assert a==48
print('scalar maximizing witness',a,hex(v))

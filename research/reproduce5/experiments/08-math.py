from fractions import Fraction as F
from math import prod
# Verify Research 15 field premise by checking all distinct nonzero powers.
n=1<<20
seen=bytearray(n)
x=1
for i in range(n-1):
 assert x and not seen[x]
 seen[x]=1
 x<<=1
 if x>=n:x^=n+9
assert x==1 and sum(seen)==n-1
print('nonzero powers of X',sum(seen))
B=n*(n-1)//2
V=B*F(1,2**36)+n*(n-1)*(n-2)*F(1,2**54)
p=(V/(V+B**2*F(1,2**72)))**8
mu=F(28284,10000)
assert 1<mu and mu**2<8
q=(mu/(mu+(mu-1)**2))**8
print('false pass caps (decimal displays)',float(p),float(q),float(p+q))
assert p+q<F(8117280,10**9)
assert max(p,q)<F(6171,10**6)
# ln 2 = 2 atanh(1/3), with geometric tail
terms=60
lo=sum(F(2,(2*i+1)*3**(2*i+1)) for i in range(terms))
hi=lo+F(2,(2*terms+1)*3**(2*terms+1))*F(9,8)
K=1<<256
def bounds(q):
 a=q*(q-1)//2
 b=q*(q-1)*(2*q-1)//6
 lower=F(a,K)+F(b,2*K*K)
 upper=lower+F(a*a,3*K*K*(K-q+1))
 return lower,upper
l,r=1,2*(1<<128)
while r-l>1:
 k=(l+r)//2
 if bounds(k)[1]<lo:l=k
 elif bounds(k)[0]>hi:r=k
 else:raise ArithmeticError
assert bounds(l)[1]<lo<hi<bounds(r)[0]
print('exact q for half success',r)
u,v=bounds(1<<128)
def expneg(t,n):
 term=s=F(1)
 for j in range(1,n+1):
  term*= -t/j
  s+=term
 return s
assert 0<u<=v<1
assert F(3934693402,10**10)<1-expneg(u,14)<=1-expneg(v,15)<F(3934693403,10**10)
print('birthday at 2^128 strictly between 0.3934693402 and 0.3934693403')

import itertools as it,collections
src=open('experiments/field04.py').read()
exec(src[:src.index('def hua')])
exec(src[src.index('def gf'):src.index('def lin')])
def rot(x,n):return ((x<<n)|(x>>(8-n)))&255
def D(x):return x^rot(x,1)^rot(x,4)
def E(x):return rot(D(x),6)
assert all(D(D(x))==rot(x,2) and E(D(x))==x and I[E(S[x]^165)]==x for x in R)
def rank(cols):
 p={}
 for v in cols:
  while v:
   k=v.bit_length()
   if k not in p:p[k]=v;break
   v^=p[k]
 return len(p)
def comm(x,k):return D(gf(x,k))^gf(D(x),k)
print('scalar commutator ranks',collections.Counter(rank([comm(1<<i,k) for i in range(8)]) for k in R))
m=[1,1,4,1,8,5,2,9]
def matrix(x):
 z=0
 for i in range(8):
  for j in range(8):
   z^=comm((x>>(8*j))&255,m[(j-i)%8])<<(8*i)
 return z
print('M commutator rank',rank([matrix(1<<j) for j in range(64)]))
print('scalar 3 kernel',[x for x in R if not comm(x,3)])

print('inverse first 16',[I[E(x^165)] for x in range(16)])
for a in range(1,256):
 for b in R:
  c=E(b)
  if not c:v=0
  else:
   q=I[gf(a,c)]
   u=q;t=0
   for i in range(8):t^=u;u=gf(u,u)
   v=(2 if not t else 0)+2*(q==1)
  assert sum((S[x]^S[x^a])==b for x in R)==v
print('all 65280 differential counts verified')
def mix(x):
 return sum(__import__('functools').reduce(int.__xor__,(gf((x>>(8*j))&255,m[(j-i)%8]) for j in range(8)))<<(8*i) for i in range(8))
def layer(x):return sum(D(x>>(8*j)&255)<<(8*j) for j in range(8))
def power(f,n,v):
 for i in range(n):v=f(v)
 return v
for n in range(1,9):
 print('power',n,'ranks',[rank([power(layer,k,power(mix,n,1<<j))^power(mix,n,power(layer,k,1<<j)) for j in range(64)]) for k in range(1,9)])

import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
R=range(256)
F=[x^S[0] for x in S]
G=[F.index(i) for i in R]
def hua(x,y):
 if not x:return 0
 if x==y:return y
 return G[F[x]^F[x^y]]^x
sq=[hua(x,1) for x in R]
print('square image',len(set(sq)))
def mul(x,y):
 if not y:return 0
 return hua(sq.index(x),hua(1,y))
def gf(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x=x*2^(285 if x&128 else 0)
 return z
I=[0]+[next(y for y in R if gf(x,y)==1) for x in R if x]
def lin(A,x):return __import__('functools').reduce(int.__xor__,(v for i,v in enumerate(A) if x>>i&1),0)
solutions=[]
for n in range(2,256):
 a=[1]
 for i in range(8):a.append(mul(a[-1],n))
 if a[8]!=lin(a[:8],29):continue
 A=a[:8];B=[F[lin(A,I[1<<i])] for i in range(8)]
 if len(set(lin(A,x) for x in R))==256 and all(F[lin(A,x)]==lin(B,I[x]) for x in R):
  print('input basis,output basis',A,B)
  solutions.append((A,B))
print('solutions',len(solutions))
def B(x):return x^((x<<1|x>>7)&255)^((x<<4|x>>4)&255)
assert all(S[x]==(165^B(I[x])) for x in R)
print('field multipliers',[k for k in R if all(gf(k,x)==B(x) for x in R)])
print('commuting scalars',[k for k in R if all(gf(k,B(x))==B(gf(k,x)) for x in R)])
assert all(sum(S[u]^S[u^a]==B(I[a]) for u in R)==4 for a in range(1,256))

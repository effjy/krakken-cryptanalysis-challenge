exec(open('experiments/base08.py').read())
def mod(x,f):
 while x.bit_length()>=f.bit_length():x^=f<<(x.bit_length()-f.bit_length())
 return x
def gcd(x,y):
 while y:x,y=y,mod(x,y)
 return x
def mul(x,y):
 z=0
 while y:
  b=y&-y;z^=x<<(b.bit_length()-1);y^=b
 return z
def power(x,n,f):
 r=1
 while n:
  if n&1:r=mod(mul(r,x),f)
  x=mod(mul(x,x),f);n>>=1
 return r
def cyclic(cols,x):
 P={}
 for i in range(257):
  z=x;c=1<<i
  while z:
   j=z.bit_length()
   if j not in P:P[j]=(z,c);break
   v,t=P[j];z^=v;c^=t
  else:return c
  z=0
  while x:
   b=x&-x;z^=cols[b.bit_length()-1];x^=b
  x=z
def div(x,f):
 q=0
 while x.bit_length()>=f.bit_length():
  t=x.bit_length()-f.bit_length();q^=1<<t;x^=f<<t
 assert not x
 return q
for label,g in [('L',L),('BL',lambda x:F(L(x)))]:
 cols=[N(raw(g(N(b''.join(bytes([b])*8 for b in raw(1<<i,32)))))[::8]) for i in range(256)]
 f=1
 for i in range(256):
  h=cyclic(cols,1<<i);f=mul(f,div(h,gcd(f,h)))
  if f.bit_length()==257:break
 print(label,hex(f),flush=True)
 x=2;d=0
 while f>1:
  d+=1;x=mod(mul(x,x),f)
  h=gcd(f,x^2)
  if h!=1:
   print(d,hex(h),h.bit_length()-1)
   while h!=1:
    print("factor",hex(h));f=div(f,h);h=gcd(f,h)
for name,g,n in [('L',L,32),('BL',lambda x:F(L(x)),16)]:
 P={}
 for i in range(2048):
  x=1<<i
  for _ in range(n):x=g(x)
  add(P,x^(1<<i))
 print(name,n,'fixed dim',2048-len(P))
import math,subprocess
cert={2}
def prove(q):
 if q in cert:return
 fac=list(map(int,subprocess.check_output(['factor',str(q-1)],timeout=3).split()[1:]))
 assert math.prod(fac)==q-1
 for p in set(fac):prove(p)
 a=next(a for a in range(2,500) if pow(a,q-1,q)==1 and all(math.gcd(pow(a,(q-1)//p,q)-1,q)==1 for p in set(fac)))
 cert.add(q)
 print('lucas',q,a,fac)
for d,h,primes in [
 (113,0x3c8c9de0fd8f6316c988ba0443059,[3391,23279,65993,1868569,1066818132868207]),
 (137,0x268f34aa9d264f109b92e3a7b68306623d3,[32032215596496435569,5439042183600204290159]),
 (250,0x436e78ada72453e149b279bd2080d7d92ee7972255756358a7f82ab208b0a27,[31,601,1801,269089806001,4710883168879506001,3,11,251,4051,229668251,5519485418336288303251])]:
 n=(1<<d)-1
 assert math.prod(primes)==n and power(2,n,h)==1
 for q in primes:
  prove(q)
  if power(2,n//q,h)==1:n//=q
 print('order',d,n)

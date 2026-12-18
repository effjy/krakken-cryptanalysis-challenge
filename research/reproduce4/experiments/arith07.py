exec(open('experiments/domain07.py').read().split('def row')[0])
def stable(c,x,n):
 t=(c&-c).bit_length()-1 if c else n
 return t>=n-2 or (x%(1<<(n-1)))<(1<<t)
def lift(c,x,n):
 return ((x+c)%(1<<n))^c
for n in range(2,8):
 r=range(1<<n)
 count=0
 for c0 in r:
  for x in r:
   z=lift(c0,x,n)
   ok=all((((a+c0)^( (a^x)+c0))%(1<<n))==z for a in r)
   assert ok==stable(c0,x,n)
   count+=ok
 print(n,count)
M=2**64-1
def pair(a,b):
 w=apply(a|(b<<128),'pressure_arx_scalar')
 return w&M,w>>128&M
def simultaneous(b,x):
 f=b^(b>>17);q=lift(f,x,64)
 return stable(f,x,64) and stable(b,(q^(q<<31))&M,64)
for b in [0,1,2,1<<17,(1<<17)|1,1<<62,1<<63,M]:
 ok=[]
 for i in range(64):
  x=1<<i
  if not simultaneous(b,x):continue
  ok.append(i)
  assert len({tuple(u^v for u,v in zip(pair(a,b),pair(a^x,b))) for a in [0,1,M]+[N(hashlib.shake_128(raw(t,2)).digest(8)) for t in range(64)]})==1
 print('b,accepted bit indices',hex(b),ok)

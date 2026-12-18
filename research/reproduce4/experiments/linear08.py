exec(open('experiments/base08.py').read())
n=2048
basis=[1<<i for i in range(n)]
def transpose(cols):
 rows=[0]*n
 for i,x in enumerate(cols):
  while x:
   t=x&-x;rows[t.bit_length()-1]|=1<<i;x^=t
 return rows
def action(cols):
 tables=[]
 for j in range(0,n,8):
  T=[0]
  for x in cols[j:j+8]:T+=[v^x for v in T]
  tables.append(T)
 def f(x):
  z=0
  for t,b in zip(tables,raw(x)):z^=t[b]
  return z
 return f
a=[L(v) for v in basis];b=[F(v) for v in basis]
assert all(a[i]==apply(v,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar') and b[i]==apply(v,'butterfly_diffusion_scalar') for i,v in enumerate(basis))
at=transpose(a);bt=transpose(b)
def fixed(rows):
 P={}
 for v,x in zip(basis,rows):add(P,v^x)
 vec,=orth(P,n)
 return vec
def closure(x,f,g):
 assert x==f(x)
 print('fixed',hex(x))
 P={};Q=[x];add(P,x);sizes=[1]
 while Q:
  U=[]
  for w in Q:
   for z in (f(w),g(w)):
    if add(P,z):U.append(z)
  Q=U;sizes.append(len(P))
  if len(P)==n:break
 print('closure',sizes,flush=True)
closure(fixed(at),L,F)
closure(fixed(a),action(at),action(bt))
def shift(x):
 a=raw(x)
 return N(b''.join(a[i+7:i+8]+a[i:i+7] for i in range(0,256,8)))
def nil(x,k):
 for _ in range(k):x^=shift(x)
 return x
for v in basis:
 assert shift(L(v))==L(shift(v)) and shift(F(v))==F(shift(v))
for name,g in [('L',L),('BL',lambda x:F(L(x))),('B',F)]:
 def f(x):return N(raw(g(N(b''.join(bytes([b])*8 for b in raw(x,32)))))[::8])
 # polynomial of cyclic vector via elimination
 P={};x=1
 for j in range(257):
  z=x;w=1<<j
  while z:
   k=z.bit_length()
   if k not in P:P[k]=(z,w);break
   v,u=P[k];z^=v;w^=u
  else:break
  x=f(x)
 print('cyclic',name,j,hex(w))
for k in range(1,8):
 for label,g in [('chi',C),('P',lambda x:apply(x,'pressure_arx_scalar')),('round diff',lambda x:real(x,1)^real(0,1))]:
  for j in range(256):
   v=nil(N(hashlib.shake_128(raw(j,2)).digest(256)),8-k)
   if nil(g(v),k):
    print(k,label,'failure',j);break
  else:print(k,label,'no failure')
def combine(x,m):
 z=0
 for _ in range(8):
  if m&1:z^=x
  m>>=1;x=shift(x)
 return z
for m in range(256):
 if m.bit_count()==1:continue
 idx=[(-j)%8 for j in range(8) if m>>j&1]
 x=0 if not m.bit_count()%2 else (1<<(8*idx[0]))^(2<<(8*idx[1]))
 assert combine(C(x),m)!=C(combine(x,m))
print('248 nonmonomials fail chi')
for j in range(1,8):
 m=1<<j
 P0=lambda x:apply(x,'pressure_arx_scalar')
 v=next(1<<(128+b) for b in range(64) if P0(combine(1<<(128+b),m))!=combine(P0(1<<(128+b)),m))
 print('pressure failure shift,bit',j,v.bit_length()-1)

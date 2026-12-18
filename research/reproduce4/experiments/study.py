import re, itertools as it, collections as co, hashlib, ctypes as ct, sys
S=[int(x,16) for x in re.findall(r'0x[\da-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
B=range(256)
assert sorted(S)==list(B)
D=[co.Counter(S[x]^S[x^a] for x in B) for a in B]
d,a,h=max((v,a,h) for a in range(1,256) for h,v in D[a].items())
print('DDT max,input,output',d,a,h,'hist',sorted(co.Counter(D[i][j] for i in range(1,256) for j in B).items()))
def transform(f,walsh):
 for k in range(8):
  for i in B:
   if i>>k&1:
    j=i^(1<<k)
    if walsh:f[j],f[i]=f[j]+f[i],f[j]-f[i]
    else:f[i]^=f[j]
 return f
W=[];degrees=[]
for b in range(1,256):
 f=[(b&v).bit_count()%2 for v in S]
 W.extend(map(abs,transform([1-2*t for t in f],True)))
 degrees.append(max(i.bit_count() for i,v in enumerate(transform(f,False)) if v))
print('absolute Walsh',sorted(co.Counter(W).items()),'degree',co.Counter(degrees))
def mul(a,b):
 t=0
 while b:
  if b&1:t^=a
  a=(a<<1)^(285 if a&128 else 0); b>>=1
 return t
T=[[mul(a,b) for b in B] for a in B]
I=[0]+[T[i].index(1) for i in range(1,256)]
R=range(8)
m=[1,1,4,1,8,5,2,9]
M=[[m[(j-i)%8] for j in R] for i in R]
def kernel(rows,cols):
 A=[[M[i][j] for j in cols] for i in rows]
 p=[]
 for j in range(len(cols)):
  r=len(p)
  i=next((i for i in range(r,len(A)) if A[i][j]),None)
  if i is None:continue
  A[i],A[r]=A[r],A[i]
  A[r]=[T[I[A[r][j]]][x] for x in A[r]]
  for i in range(len(A)):
   if i!=r and A[i][j]:A[i]=[x^T[A[i][j]][y] for x,y in zip(A[i],A[r])]
  p.append(j)
 if len(p)==len(cols):return
 j=next(i for i in range(len(cols)) if i not in p)
 x=[0]*8;x[cols[j]]=1
 for i,k in enumerate(p):x[cols[k]]=A[i][j]
 return x
def apply(x):
 y=[0]*8
 for i,j in it.product(R,repeat=2):y[i]^=T[M[i][j]][x[j]]
 return y
C=lambda k:list(it.combinations(R,k))
for k in range(1,9):
 for r in range(8,k-2,-1):
  n=0
  for rows,cols in it.product(C(r),C(k)):
   x=kernel(rows,cols)
   if x:
    n+=1;w=x
  print('columns,zero rows,deficient,total',k,r,n,len(C(r))*len(C(k)))
  if n:
   print('witness',w,apply(w));break
F=[0]+[next(j for j,v in D[i].items() if v==4) for i in range(1,256)]
print('pole candidates',[p for p in B if all(S[x^p]^S[p]==F[x] for x in B)])
L=ct.CDLL('./experiments/scalar.so')
U=ct.c_uint64; State=U*32
assert sys.byteorder=='little'
L.init_rc_vectors()
L.rc_get.restype=ct.POINTER(U)
assert b''.join(ct.string_at(L.rc_get(i),256) for i in range(8))==hashlib.shake_128(b'Krakken-2048 Abyssal v1 - Primary ').digest(2048)
print('SHAKE match')
for j in R:
 for b in R:
  s=State();s[4*j]=1<<b;L.tentacle_mds_scalar(s)
  assert list(s)[::4]==apply([int(i==j)<<b for i in R])
print('64 M basis checks')
def pair(a,b):
 y=S[a^b];return y,S[b^y]
counts=co.Counter()
for x,b in it.product(B,repeat=2):
 y,z=pair(x,b);u,v=pair(x^a^h,b^h)
 counts[y^u,z^v]+=1
 s=State();s[0]=x;s[4]=b<<32;L.chi_scalar(s)
 assert s[0]&255==y and s[4]>>32&255==z
assert counts[h,0]==256*d
print('pair C matches 65536, delta',a^h,h,'to',h,0,'count',counts[h,0])
# invert first linear layer for a single byte at chi input lane zero
def pre(t):
 x=[t]+[0]*7
 for _ in range(7):x=apply(x)
 scale=1
 for _ in range(8):scale=T[scale][3]
 s=State()
 for i in R:
  v=T[I[scale]][x[i]]
  s[4*i]=v<<32
 L.theta_scalar(s)
 check=State(*s)
 for fn in (L.theta_scalar,L.tentacle_mds_scalar,L.rho_scalar,L.pi_scalar):fn(check)
 assert list(check)==[t]+[0]*31,(t,rho,x,scale,list(check))
 return s
rho=list(map(int,re.findall(r'\d+',open('krakken.c').read().split('int rho[32] = {')[1].split('}')[0])))
def project(s):
 return sum(((s[7*i%32]>>((11+[0,7,0,19][i%4])%64))&1)<<i for i in range(32))
def predict(y,z):
 s=State();s[0]=y;s[4]=z<<32
 L.butterfly_diffusion_scalar(s)
 return sum(((s[i]^s[i^2]^(s[i+2]>>17 if i%4<2 else s[i]^(s[i]>>17)))&1)<<i for i in range(32))
# second member low bit is original high-lane bit 0 XOR updated first bit
def basis(values):
 piv={}
 for v in values:
  while v:
   i=v.bit_length()-1
   if i not in piv:piv[i]=v;break
   v^=piv[i]
 return piv
p=basis([predict(1<<i,0) for i in R]+[predict(0,1<<i) for i in R])
print('projection rank',len(p),'basis',list(map(hex,p.values())))
for rounds in [1,2,8]:
 vals=[]
 for t in B:
  s=pre(t)
  if rounds==1 and t==1:print('input delta LE',bytes(s).hex())
  L.krakken_permute_scalar_rounds(s,rounds)
  vals.append(project(s))
  if rounds==1:
   y,z=pair(t,0);u,v=pair(0,0)
   assert vals[-1]^vals[0]==predict(y^u,z^v)
 diff=[v^vals[0] for v in vals]
 print('rounds,rank,OR',rounds,len(basis(diff)),hex(__import__('functools').reduce(int.__or__,diff)))

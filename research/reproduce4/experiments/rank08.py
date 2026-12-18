exec(open('experiments/base08.py').read())
# row vectors for original L
rows=[0]*2048
for i in range(1280):
 w=apply(1<<i,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar')
 while w:
  t=w&-w;rows[t.bit_length()-1]|=1<<i;w^=t
def rank(K,n):
 p={}
 for k in K:
  for j in (k,k^36):
   for b in range(8):add(p,rows[8*j+b]%(1<<(8*n)))
 return len(p)
D=collections.Counter()
for line in open('evidence/list05.txt'):
 z,n,top,ops,d=line.split();n=int(n);d=int(d,16);K=keys(L(d))
 D[len(K),rank(K,n),rank(K,160)]+=1
print('counts',D)
for n in [1,2,4,8,16,32,64,128,159]:
 print('cell ranks',n,collections.Counter(rank([k],n) for k in range(256) if not k&32))
hist=collections.Counter()
for line in open('evidence/list05.txt'):
 z,n,t,c,d=line.split()
 if int(z)<6:continue
 K=keys(L(int(d,16)))
 for N0 in sorted({int(n),160}):
  r=rank(K,N0)
  isol=[k for k in K if r-rank([j for j in K if j!=k],N0)==16]
  hist[len(K),N0==160,r,len(isol)]+=1
print('isolation',hist)
for l in open('evidence/list05.txt'):
 z,n,t,c,d=l.split()
 if z!='7' or n!='89':continue
 K=keys(L(int(d,16)))
 print('drops',[rank(K,89)-rank([j for j in K if j!=k],89) for k in K])
import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
def proj(x):
 y=apply(x,'butterfly_diffusion_scalar','pressure_arx_scalar','ink_cloud_shuffle')
 return sum((y>>(64*(i*7%32)+[11,18,11,30][i%4])&1)<<i for i in range(32))
def code(j):
 T=[0]
 for i in range(8):
  u=proj(1<<(8*j+i))
  T.extend([v^u for v in T])
 return T
def controls(K,k,n):
 P={};eq=[]
 for j in [j for j in K if j!=k]+[k]:
  for i in range(16):
   t=(rows[8*(j if i<8 else j^36)+i%8]%(1<<(8*n)))<<16
   t|=(1<<i) if j==k else 0
   while t>=65536:
    b=t.bit_length()
    if b not in P:P[b]=t;break
    t^=P[b]
   else:
    if t:eq.append(t)
 return eq
for l in open('evidence/list05.txt'):
 z,n,t,c,d=l.split()
 if z!='7':continue
 w=L(int(d,16));a=raw(w);K=keys(w);n=int(n)
 _,k,Eqs=min((len(eq),k,eq) for k in K for eq in [controls(K,k,n)])
 dim=16-len(Eqs)
 assert dim==rank(K,n)-rank([j for j in K if j!=k],n)
 A1,A2=code(k),code(k^36)
 mass=collections.Counter()
 for x in range(65536):
  p=x&255;q=x>>8
  u=S[p^q];v=S[p^q^a[k]^a[k^36]]
  o=A1[u^v]^A2[S[q^u]^S[q^a[k^36]^v]]
  f=sum(((x&e).bit_count()%2)<<i for i,e in enumerate(Eqs))
  mass[f,o]+=1
 assert max(mass.values())<=3*(1<<(dim-4))
 print('fiber',n,t,k,dim,max(mass.values()),Eqs)

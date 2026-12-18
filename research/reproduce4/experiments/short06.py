exec(open('experiments/stability06.py').read().split('def byte')[0])
import itertools
def cost(w):
 a=raw(w)
 return sum(bool(a[i]|a[i^36]) for i in range(256) if not i&32)
def check(d):
 w=apply(d,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar')
 assert L(d)==w
 return cost(w)
for n in (1,2):
 for i,j in itertools.combinations(range(4),2):
  best=100
  for s in range(1,256**n):
   d=((s&255)|((s>>8)<<256))*((1<<(64*i))+(1<<(64*j)))
   a=cost(L(d))
   if a<best:best=a;u=s
  print(n,i,j,best,hex(u))
for b in (0,1):
 def isolated(t):
  z=t
  for i in range(4):
   z|=t<<(64*(28+i));z|=((t>>1)+(b<<7))<<(64*(4+i))
  return cost(apply(z,'tentacle_mds_scalar','rho_scalar','pi_scalar'))
 print('one word slice',b,min((isolated(t),t) for t in range(1,256)),isolated(6))
for n in (1,2):
 for k in (1,2,3):
  print('highest 06',n,k,min((check(((6 if n==1 else (6<<256)+v))*((1<<(64*k))+(1<<(64*j)))),j,v) for j in range(k) for v in range(1 if n==1 else 256)))
for n,d,score in [(1,8,34),(9,1+(1<<64),15),(25,8*((1<<64)+(1<<192)),14),(41,2*(1+(1<<64))*(1+(1<<256)),13),(73,(67+(96<<256)+(193<<512))*(1+(1<<64)),11)]:
 assert check(d)==score and d.bit_length()<=n*8
 print('equal',n,hex(d),score)
for m in list(range(1,32))+list(range(40,64)):
 d=6<<(8*m)
 if m>=8:
  j=m//8%4
  d|=6<<(8*(m%8+8*(0 if j==1 else 1)+32*(m//32)))
  if m>=40:d|=d>>256
 assert check(d)==(39 if m<8 else 16 if m<16 else 17 if m<24 else 18 if m<32 else 14 if m<48 else 15)
print('unequal witnesses verified')

exec(open('experiments/activity10.py').read().split('for y in range(4):')[0])
def solve(d,n,m):
 w=L(d)
 (nb,nc,no),Q=details(w)
 def proj(a):
  b=raw(L(a))
  return N(bytes(b[k]^b[k^36] for k in Q))
 p={}
 for i in range(8*n):
  t=proj(1<<i);u=1<<i
  while t:
   k=t.bit_length()
   if k not in p:p[k]=(t,u);break
   v,b=p[k];t^=v;u^=b
 pad=lambda l:(6<<(8*l))^(128<<1272)
 for tgt in it.product(*Q.values()):
  t=N(bytes(tgt))^proj(pad(n));b=0
  while t and t.bit_length() in p:
   v,h=p[t.bit_length()];t^=v;b^=h
  if t:continue
  a=b^pad(n);a2=a^d
  assert a2^pad(m)<1<<(8*m)
  names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar']
  z=apply(a,*names)^apply(a2,*names)
  assert sum(map(bool,raw(z)))==no
  print('witness n m bytes cells ops rank variables',n,m,nb,nc,no,len(p),8*len(Q),'base',hex(b),'xor',hex(d))
  return
 print('failed',n,m,nb,nc,no,len(p))
for n,x in [(89,2),(121,126+206*256)]:
 solve(theta(row(1,x<<8)),n,n)
for m in range(88,96):
 d=theta(row(1,12<<8)<<(8*(m%8)))
 for n in range(m):
  # try first 8 
  if n==8:solve(d,n,m)
solve(1+(1<<64),9,9)
solve(8*((1<<64)+(1<<192)),25,25)

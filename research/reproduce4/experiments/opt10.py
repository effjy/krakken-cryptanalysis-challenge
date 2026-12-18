exec(open('experiments/activity10.py').read().split('for y in range(4):')[0])
def min_solve(d,n,pad,best):
 w=raw(L(d))
 (nb,nc,no),Q=details(N(w))
 if no>=best:return None
 # equations as eight rows for first S input, low bit RHS
 vec=[]
 for i in range(8*n):
  a=raw(L(1<<i));vec.append(a)
 o=raw(L(pad))
 groups=[]
 for k,targets in Q.items():
  rows=[sum((((a[k]^a[k^36])>>b)&1)<<(i+1) for i,a in enumerate(vec)) for b in range(8)]
  groups.append([[t|(((v^o[k]^o[k^36])>>b)&1) for b,t in enumerate(rows)] for v in targets])
 result=None
 def rec(p,i,lost):
  nonlocal best,result
  if no+lost>=best:return
  if i==len(groups):
   sol=0
   for t in sorted(p):
    if (((sol<<1)|1)&p[t]).bit_count()%2:sol|=1<<(t-2)
   z=pad^sol
   names=['theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar','chi_scalar']
   out=apply(z,*names)^apply(z^d,*names)
   score=sum(bool(t) for t in raw(out))
   assert score<=no+lost
   best=score;result=(score,nb,nc,d,sol)
   return
  for sys0 in groups[i]:
   p1=p.copy()
   for v in sys0:
    while v>1:
     k=v.bit_length()
     if k not in p1:p1[k]=v;v=0;break
     v^=p1[k]
    if v==1:break
   else:rec(p1,i+1,lost)
  rec(p,i+1,lost+1)
 rec({},0,0)
 return result
D=[int(l.split()[1],16) for l in open('evidence/oneword10.txt') if l.startswith('candidate')]
for n in range(1,9):
 pad=(6<<(8*n))^(128<<1272)
 best=68
 for i in range(n):
  for z in D:
   r=min_solve(z<<(8*i),n,pad,best)
   if r:
    best=r[0];ans=r
 assert best<=67
 print(n,*ans[:3],hex(ans[3]),hex(ans[4]))

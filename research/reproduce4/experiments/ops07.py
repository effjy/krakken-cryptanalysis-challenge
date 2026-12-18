exec(open('experiments/domain07.py').read().split('for y in range(4):')[0])
import re,collections
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
def keys(a):return [i for i in range(256) if not i&32 and (a[i] or a[i^36])]
for l in open('evidence/domain07.txt'):
 if not l.startswith('witness'):continue
 _,m,c,d=l.split();m=int(m);d=int(d,16)
 a=raw(L(d));K=keys(a)
 Q={i:[u for u in range(256) if S[u]^S[u^a[i]^a[i^36]]==a[i^36]] for i in K if a[i]!=a[i^36]}
 Q={i:V for i,V in Q.items() if V}
 def sel(w):
  z=raw(L(w))
  return N(bytes(z[i]^z[i^36] for i in Q))
 def op(w):
  return sum(bool(v) for v in raw(apply(L(w),'chi_scalar')^apply(L(w^d),'chi_scalar')))
 lower=len(K)+sum(a[i]!=a[i^36] for i in K)-len(Q)
 if len(Q)>12:
  print('skip',m,len(Q));continue
 targets=[0]
 for i,V in enumerate(Q.values()):targets=[z|(u<<(8*i)) for z in targets for u in V]
 P={}
 hist=collections.Counter()
 excluded=[]
 for n in range(m):
  pad=(6<<(8*n))^(128<<1272)
  def reduce(t):
   b=0
   while t:
    j=t.bit_length()
    if j not in P:break
    v,w=P[j];t^=v;b^=w
   return t,b
  solution=None
  for t in targets:
   r,b=reduce(t^sel(pad))
   if not r:solution=b;break
  if solution!=None:
   assert op(pad^solution)==lower
   hist['attained']+=1
  else:hist['excluded']+=1;excluded.append(n)
  if n==0:first=op(pad)
  for j in range(8*n,8*n+8):
   t,b=reduce(sel(1<<j))
   if t:P[t.bit_length()]=t,b^(1<<j)
 print(m,c,lower,first,len(Q),len(targets),dict(hist),excluded)

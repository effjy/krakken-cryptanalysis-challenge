exec(open('experiments/base08.py').read().replace('check08.so','check10.so'))
import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
opts=collections.defaultdict(list)
for t,u in it.product(range(1,256),range(256)):
 q=S[u]^S[u^t];opts[t^q,q].append(u)
def details(w):
 a=raw(w);K=keys(w)
 Q={k:opts[a[k],a[k^36]] for k in K if opts[a[k],a[k^36]]}
 return (sum(map(bool,a)),len(K),len(K)+sum(a[k]!=a[k^36] for k in K)-len(Q)),Q
def counts(w):return details(w)[0]
def mask(w):return sum(1<<k for k in keys(w))
for y in range(4):
 arr=[post(row(y,x<<8)) for x in range(1,256)]
 print(y,'min',min((counts(w)[-1],i+1,counts(w)) for i,w in enumerate(arr)))
 for j in range(1,5):
  B=[post(row(y,x<<8)<<(8*j)) for x in range(1,256)]
  BB=set(map(mask,B));print(j,min((a|b).bit_count() for a in map(mask,arr) for b in BB))
for y in range(4):
 for j in range(1,5):
  X=[{mask(apply(row(y,1<<(8*i+b))<<(8*t),'rho_scalar','pi_scalar')) for b in range(8)} for t in (0,j) for i in range(8)]
  # minimal masks by enumerating hitting sets
  def supports(start):
   Z={0}
   for inds in it.combinations(range(start,start+8),5):
    for hits in it.product(*(X[q] for q in inds)):Z.add(sum(set(hits)))
   return {a for a in Z if 0<a and a.bit_count()<=6}
  a,b=supports(0),supports(8)
  print('union',y,j,min((i|k).bit_count() for i in a for k in b))

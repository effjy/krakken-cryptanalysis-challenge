exec(open('experiments/short06.py').read().split('for n in (1,2):')[0])
def inp(x,j):
 a=sum((((x>>(16*i))%65536)<<(64*(4*i+5))) for i in range(3))
 w=A(*[int.from_bytes(raw(a)[k:k+8][-j:]+raw(a)[k:k+8][:-j],'little') for k in range(0,256,8)])
 lib.theta_scalar(w)
 return N(bytes(w))
def slots(w):
 a=raw(w)
 return {i for i in range(256) if not i&32 and a[i]|a[i^36]}
cols=[apply(inp(1<<i,0),'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar') for i in range(48)]
keys=set.union(*map(slots,cols))
mats={k:[sum(((v>>(8*j+b))&1)<<i for i,v in enumerate(cols)) for j in (k,k^36) for b in range(8)] for k in keys}
found=set()
for free in itertools.combinations(keys,5):
 p={}
 for k in keys.difference(free):
  for row in mats[k]:add(p,row)
 space=[0]
 for t in orth(p,48):space+=[u^t for u in space]
 found.update(space[1:])
D={inp(t,j) for t in found for j in range(8)}
old={int(l.split()[-1],16) for l in open('evidence/list05.txt') if int(l.split()[0])<=5}
assert D==old
print('transpose match',len(found),len(D))
import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
ok=0
for d in D:
 a=raw(L(d));ks=sorted(slots(L(d)))
 if len(ks)==4:
  assert sum(a[k]!=a[k^36] and all(S[i]^S[i^a[k]^a[k^36]]!=a[k^36] for i in range(256)) for k in ks)>=2
  continue
 opts=[[i for i in range(256) if a[k]==a[k^36] or S[i]^S[i^a[k]^a[k^36]]==a[k^36]] for k in ks]
 if not all(opts):continue
 assert all(len(t)==2 for t in opts)
 P={};n=(d.bit_length()+7)//8
 for j in range(n*8):
  a=raw(L(1<<j));v=N(bytes(a[k]^a[k^36] for k in ks))
  for b in range(40):
   if v>>b&1:P[b]=P.get(b,0)|(1<<j)
 Q={}
 for row in P.values():add(Q,row)
 assert len(Q)==40 and raw(d)[n-1]!=6
 ok+=1
print('full rank five-operation directions',ok)

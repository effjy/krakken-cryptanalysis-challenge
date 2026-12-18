exec(open('experiments/domain05.py').read().split('def inp')[0])
import re
S=[int(t,16) for t in re.findall('0x[0-9a-fA-F]+',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
eligible=[]
for line in open('evidence/list05.txt'):
 a,l,b,k,d=line.split()
 if int(k)==5:eligible.append((int(l),int(d,16)))
assert len(eligible)==24
for l,d in eligible:
 pairs=cells(L(d))
 assert len(pairs)==5
 for p,q in pairs.values():
  assert p!=q and sum(S[i]^S[i^p^q]==q for i in range(256))==2
 P={}
 for i in range(8*l):
  a=raw(apply(1<<i,'theta_scalar','tentacle_mds_scalar','rho_scalar','pi_scalar'))
  add(P,N(bytes(a[k]^a[k^36] for k in pairs)))
 assert len(P)==40
print('24 directions verified, rank 40 at shortest prefix, two solutions per cell')
for n in range(153,161):
 print(n,sum(l<=n for l,d in eligible),8*n-35)

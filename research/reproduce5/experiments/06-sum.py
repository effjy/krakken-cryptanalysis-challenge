import sys
from fractions import Fraction as F
from math import log2
lines=[s.split() for s in open(sys.argv[1])]
caps={m:(int(sub),F(l),int(k)) for tag,m,sub,l,k in (s for s in lines if s[0]=='cap')}
nibbles=[F(s[2]) for s in lines if s[0]=='nibble']
print('nibble L1 sum, sum squares',sum(nibbles),sum(x*x for x in nibbles))
for dim,bound in [(8,586),(10,446)]:
 c=[(l/8**k,k,m) for m,(s,l,k) in caps.items() if s or dim==10]
 print('dimension',dim,'count',len(c))
 assert len(c)==2**dim-1
 t=sum(x*x for x,k,m in c)
 assert t<F(1,2**bound)
 print('K range',min(k for x,k,m in c),max(k for x,k,m in c))
 print('sum squares',t,'passes',t< F(1,2**bound),'negative log2 root',-log2(t)/2)
 print('largest',[(m,k,-log2(x)) for x,k,m in sorted(c,reverse=True)[:4]])

from decimal import Decimal as D,getcontext
from math import comb
from fractions import Fraction as F
import hashlib,re
getcontext().prec=125
# independent check of confidence arithmetic, decimals diagnostic
n=1<<20
j=D(2)**-36
ratio=1/(comb(n,2)*j)+D(4)*(n-2)/(n*(n-1)*j.sqrt())
m=D(8).sqrt()
print('R15',float((ratio/(1+ratio))**8),float((1/(1+(m-1)**2/m))**8))
t=D('.99')*D(2)**D('2.75')
print('Poisson R14',float((1+t)*(-t).exp()/(1-D('-13.1072').exp())))
for p,k in [(D('.098'),1502),(D('.5646'),9077)]:
 z=D(comb(16384,k))*p**k*(1-p)**(16384-k);s=z
 for i in range(k,0,-1):
  z*=i*(1-p)/((16385-i)*p);s+=z
 print('reverse tail',k,float(s))
for m,v in [(D(32768)*D('.002'),D(32768)*D('.046')*D('.954')),(D(32768)*D('.005'),D(8192)),(D('2.68'),D('3.68'))]:
 print('R14',float((1/(1+m*m/v)+D(3)/131072)**12))
# alternate byte check by parity bit sets
s=[int(x,16) for x in re.findall('0x..',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0])]
assert sorted(s)==list(range(256))
def signs(xs):
 return [sum(((i&x).bit_count()%2)<<b for b,x in enumerate(xs)) for i in range(256)]
a,b=signs(range(256)),signs(s)
W=max(abs(256-2*(x^y).bit_count()) for x in a for y in b[1:])
from collections import Counter
d=max(max(Counter(s[i]^s[i^j] for i in range(256)).values()) for j in range(1,256))
print('byte',W,d);assert (W,d)==(32,4)
# exact sum check with common denominator
caps=[line.split() for line in open('evidence/06-caps.txt') if line.startswith('cap ')]
for dim,h in [(8,586),(10,446)]:
 z={int(a,16):F(b)/8**int(c) for _,a,u,b,c in caps if int(u) or dim==10}
 assert len(z)==2**dim-1 and 0 not in z
 den=max(x.denominator for x in z.values())
 assert all(den%x.denominator==0 for x in z.values())
 tot=sum(int(x*den)**2 for x in z.values())
 print('V',dim,'integer floor of negative log2 energy', (den**2//tot).bit_length()-1)
 assert tot<<h < den**2
def rank(rows,low):
 p={}
 for x in rows:
  while x:
   j=x&-x if low else x.bit_length()
   if j not in p:p[j]=x;break
   x^=p[j]
 return len(p)
for name,count in [('inverse',4845),('degree',5985)]:
 data=open('evidence/11-'+name+'.bin','rb').read()
 assert len(data)==256*count
 rows=[int.from_bytes(data[i:i+256],'little') for i in range(0,len(data),256)]
 print(name,hashlib.sha256(data).hexdigest(),count)
 for k in ([2048] if name=='inverse' else [2048,256]):
  vals=[v&((1<<k)-1) for v in rows]
  r=rank(vals,False);print('width rank',k,r)
  assert r==rank(reversed(vals),True)==k

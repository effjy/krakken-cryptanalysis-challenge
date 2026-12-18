import subprocess,sys,hashlib,re,collections
assert sys.byteorder=='little'
raw=subprocess.check_output([sys.argv[1]])
assert len(raw)==2048*256
print('L',hashlib.sha256(raw).hexdigest())
cols=[int.from_bytes(raw[i:i+256],'little') for i in range(0,len(raw),256)]
s=bytes(int(x,16) for x in re.findall('0x..',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0]))
D=[[0]*256 for i in range(256)]
for i in range(256):
 for j in range(256):D[i][s[j]^s[i^j]]+=1
mx=list(map(max,D))
assert set(mx[1:])=={4}
exps=[]
for a in range(256):
 row=[]
 for b in range(256):
  n=max(t*mx[b^u] for u,t in enumerate(D[a^b]))
  assert n&(n-1)==0
  row.append(17-n.bit_length())
 exps.append(row)
print('cell exponents',collections.Counter(sum(exps,[])))
pairs=[(8*(8*p+y)+j,8*(8*p+y+4)+(j^4)) for p in range(4) for y in range(4) for j in range(8)]
def weights(i,k):
 z=0
 for j in range(8):
  if k>>j&1:z^=cols[8*i+j]
 a=z.to_bytes(256,'little')
 return [(l,exps[a[x]][a[y]]) for l,(x,y) in enumerate(pairs) if a[x]|a[y]]
allcases=[(sum(t for _,t in weights(i,k)),i,k) for i in range(256) for k in range(1,256)]
print('full minimum and byte,value',min(allcases),'total',len(allcases))
rows=[sum(((x>>j)&1)<<i for i,x in enumerate(cols[:1272])) for j in range(2048)]
cells=[[rows[8*q+j] for q in pair for j in range(8)] for pair in pairs]
def basis(order):
 piv={}
 selected=set()
 for l in order:
  if l in selected:continue
  tmp=piv.copy()
  for x in cells[l]:
   while x:
    j=x.bit_length()
    if j not in tmp:
     tmp[j]=x
     break
    x^=tmp[j]
   if not x:break
  else:
   selected.add(l)
   piv=tmp
 return selected
floor=min(e for e,i,k in allcases if i<159)
print('H159 unrestricted-product reference',floor)
best=0
cert=[]
cases=[(i,k,weights(i,k)) for _,i,k in sorted(allcases) if i<159]
while cases:
 i,k,w=cases[0]
 order=[l for l,t in sorted(w,key=lambda a:-a[1])]
 b=basis(order+list(range(128)))
 threshold=sum(t for l,t in w if l in b)
 if threshold<floor:
  print('reduced threshold',threshold,i,k)
  floor=threshold
 cert.append(sorted(b))
 cases=[(i,k,w) for i,k,w in cases if sum(t for l,t in w if l in b)<floor]
 if len(cert)%10==0:print(len(cert),len(cases),floor)
print('H159 certified exponent',floor,'basis count',len(cert))
print('certificate hash',hashlib.sha256(str(cert).encode()).hexdigest())

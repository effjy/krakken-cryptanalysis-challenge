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
X=[[c[j]^c[j+8] for j in range(8)] for c in cells]
def insert(piv,block):
 n=len(piv)
 for x in block:
  while x:
   j=x.bit_length()
   if j not in piv:
    piv[j]=x
    break
   x^=piv[j]
 return len(piv)-n
allx={}
for row in X:insert(allx,row)
assert len(allx)==1024
def cases():
 for e,i,k in sorted(allcases):
  if i>=159:continue
  z=0
  for j in range(8):
   if k>>j&1:z^=cols[8*i+j]
  z=z.to_bytes(256,'little')
  first=0
  extra={}
  for l,(x,y) in enumerate(pairs):
   if z[x]|z[y]:
    h=6*int(z[x]!=z[y])
    first+=h
    extra[l]=exps[z[x]][z[y]]-h
  yield i,k,first,extra
todo=list(cases())
goal=322
hist=collections.Counter()
# Cover easy cases by several bases of companion bytes modulo all X.
import random
r=random.Random(404)
for j in range(32):
 piv=allx.copy()
 b=[]
 for l in r.sample(range(128),128):
  tmp=piv.copy()
  if insert(tmp,cells[l][8:])==8:
   b.append(l)
   piv=tmp
 todo=[t for t in todo if t[2]+sum(t[3].get(l,0) for l in b)<goal]
print('remaining',len(todo))
for idx,(i,k,first,extra) in enumerate(todo):
 if idx%500==0:print('processed',idx)
 if first>=goal:continue
 piv={}
 for l in extra:insert(piv,X[l])
 assert len(piv)==8*len(extra)
 score=first
 for l in sorted(extra,key=extra.get,reverse=True):
  if not extra[l]:continue
  tmp=piv.copy()
  gain=extra[l]+insert(tmp,cells[l][8:])-8
  if gain>0:
   piv=tmp
   score+=gain
  if score>=goal:break
 hist[score]+=1
 if score<goal:
  print('new floor',score,i,k)
  goal=score
print('residual cases',len(todo),'guaranteed exponent',goal)

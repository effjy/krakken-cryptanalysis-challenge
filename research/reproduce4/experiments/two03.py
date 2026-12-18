exec(open('experiments/continue03.py').read().split('bs=kernel')[0])
lib.init_rc_vectors();lib.rc_get.restype=ct.POINTER(U)
rc=lambda r: pack(lib.rc_get(r)[:32])
def invbut(w):
 a=words(w)
 for k in reversed(range(5)):
  for i in range(32):
   j=i^(1<<k)
   if i<j:
    a[j]^=rot(a[i],[13,23,37,41,53][k]);a[i]^=a[j]
 return pack(a)
def invchi(w):
 a=bytearray(w.to_bytes(256,'little'))
 for k in range(256):
  if k&32:continue
  j=k^36
  a[j]=S.index(a[j])^a[k]
  a[k]=S.index(a[k])^a[j]
 return int.from_bytes(a,'little')
def invL(w):
 a=words(w);t=[0]*32
 for i in range(32):t[i]=rot(a[(i+12*(i%4))%32],-rho[i])
 u=[0]*32
 for j,y in it.product(R,range(4)):
  row=[(v>>(8*j))&255 for v in t[y::4]]
  for _ in range(7):row=mix(row)
  for c,v in enumerate(row):u[4*c+y]|=mul(v,inv)<<(8*j)
 return pack(theta(u))
inv=next(k for k in range(256) if mul(28,k)==1)
lanes=[0,2,5,7,21,23,28,30]
def visible(w):return pack([words(w)[i] for i in lanes])
def peel(w,r):
 a=words(w);out=[0]*32;M=(1<<64)-1
 for i in lanes[::2]:
  def get(j):return rot(rot(a[7*j%32],-11)^words(rc(r))[j],-[0,7,0,19][j%4])
  u=get(i);v=(get(i+2)-(u^(u<<31)))&M
  out[i+2]=v;out[i]=(u-(v^(v>>17)))&M
 return visible(pack(out))
def basis(cols):
 p={}
 for v in cols:
  while v:
   j=v.bit_length()
   if j not in p:p[j]=v;break
   v^=p[j]
 return p
def member(p,v):
 while v:
  if v.bit_length() not in p:return False
  v^=p[v.bit_length()]
 return True
rate=(1<<1280)-1
for i in range(0,32,4):
 t=1<<(64*i+63)
 w=prefix(route(pressure(0)^pressure(t)))
 J=[j for k,v in cells(w).items() for j in ([k] if v&255!=v>>8 else [])+[k^36]]
 cols=[pack(butterfly(1<<(8*j+b))) for j in J for b in R]
 print('lane cells slots rank rate proj',i,len(cells(w)),len(J),rank([visible(v) for v in cols]),rank(pc(w)))
t=1<<(64*28+63);h=invbut(t)
p=basis([visible(v) for v in cols])
print('frozen',len(cells(h)), 'w',hex(w),'h',hex(h))
diff=invL(invchi(0)^invchi(h))
print('input diff',hex(diff),'capacity weight',(diff>>1280).bit_count())
print('span hash',hashlib.sha256(b''.join(v.to_bytes(64,'little') for v in p.values())).hexdigest())
for i in range(33):
 g=0 if not i else int.from_bytes(hashlib.shake_128(bytes([i])).digest(256),'little')
 for k in cells(h):g&=~((255<<(8*k))|(255<<(8*(k^36))))
 u=invL(invchi(g));v=u^diff
 if not i:print('base',hex(u))
 for a,b in [(u,g),(v,g^h)]:
  assert call(a,*names,'chi_scalar')==b
  assert rnd(a,1)==route(pressure(pack(butterfly(b)))^rc(0))
  assert peel(rnd(a,2)&rate,1)==visible(call(rnd(a,1),*names,'chi_scalar','butterfly_diffusion_scalar'))
 assert prefix(rnd(u,1)^rnd(v,1))==w
 for r in (2,3,8):
  f=peel(rnd(u,r)&rate,r-1)^peel(rnd(v,r)&rate,r-1)
  if r==2:assert member(p,f)
  elif not i:print('extension',r,member(p,f))
  if not i and r==2:print('peeled xor',hex(f))
for a in [x,x^d]:
 assert peel(rnd(a,1)&rate,0)==visible(call(a,*names,'chi_scalar','butterfly_diffusion_scalar'))
print('one round predicted',hex(visible(pack(butterfly(z)))))
print('checks passed')

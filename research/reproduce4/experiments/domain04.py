exec(open('experiments/check04.py').read().split('P={};bs=[]')[0])
lines=open('evidence/two03.txt').read().splitlines()
def get(tag):return next(l.split() for l in lines if l.startswith(tag))
u=int(get('base')[1],16);dd=int(get('input diff')[2],16)
h=int(get('frozen')[5],16);w=int(get('frozen')[3],16)
assert C(L(u))==0 and C(L(u^dd))==h and F(h)==1<<(64*28+63)
assert L(real(u,1)^real(u^dd,1))==w
print('capacity weight, frozen, cells',(dd>>1280).bit_count(),len(keys(h)),len(keys(w)))
M=2**64-1
def rr(a,r):return ((a>>r)|(a<<(64-r)))&M
def pairs(n):return [i for i in range(32) if not i&2 and max(i*7%32,(i+2)*7%32)<n]
def join(a):return N(b''.join(raw(v,8) for v in a))
def extract(v,n):return join([(v>>(64*j))&M for i in pairs(n) for j in [i,i+2]])
def undo(v,r,n):
 a=[]
 for i in pairs(n):
  def word(j):
   q=rr(v>>(64*(7*j%32))&M,11)^constants[32*(r-1)+j]
   return rr(q,[0,7,0,19][j%4])
  p=word(i);b=(word(i+2)-(p^(p<<31)))&M
  a.extend([(p-(b^(b>>17)))&M,b])
 return join(a)
def observed(a,b,r,n=20):
 mask=(1<<(64*n))-1
 return undo(real(a,r)&mask,r,n)^undo(real(b,r)&mask,r,n)
z=C(L(x))^C(L(x^d))
assert extract(F(z),20)==observed(x,x^d,1)==int(get('one round predicted')[3],16)
assert observed(u,u^dd,2)==int(get('peeled xor')[2],16)
print('visibility',[(n,(mask%(1<<n)).bit_count(),(val%(1<<n)).bit_count()) for n in [128,224,256,384,512,1280,2048]])
for n in [4,15,18,19,20]:
 cols=[extract(F(1<<(8*j+t)),n) for i in keys(w) for j in (i,i^36) for t in range(8)]
 # transpose
 mat=[sum(((a>>k)&1)<<i for i,a in enumerate(cols)) for k in range(128*len(pairs(n)))]
 P={}
 for a in mat:add(P,a)
 print('visible lanes, pairs, transpose rank, deficiency',n,pairs(n),len(P),len(mat)-len(P))
 if n==20:
  Q={}
  for a in cols:add(Q,a)
  dual=list(orth(Q,512))
  assert len(dual)==26 and all((v&t).bit_count()%2==0 for t in dual for v in cols)
  with open('evidence/dual04.txt','w') as f:
   for t in dual:print(f'{t:0128x}',file=f)
  for r in [2,3,8]:
   v=observed(u,u^dd,r)
   print('round, violated checks',r,sum((t&v).bit_count()%2 for t in dual))
for j in range(8):
 t=sum((v<<(64*(4*c+1)+8*j)) for c,v in enumerate((106,180,173),1))
 q=apply(t,'theta_scalar')
 print('four',j,(q.bit_length()+7)//8,hex(raw(q).rstrip(b'\0')[-1]),len(keys(L(q))))
def padded(m):
 a=bytearray(160);a[:len(m)]=m;a[len(m)]^=6;a[-1]^=128
 return bytes(a)
for n in range(320):
 m=bytes(i%256 for i in range(n))
 s=0
 for j in range(n//160):s=real(s^N(m[160*j:160*j+160]),8)
 s=real(s^N(padded(m[n//160*160:])),8)
 out=c.create_string_buffer(161)
 lib.krakken_hash_scalar(out,161,m,n)
 assert out.raw==raw(s)[:160]+raw(real(s,8))[:1]
print('padding lengths 0..319 passed')

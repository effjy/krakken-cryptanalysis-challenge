exec(open('experiments/base08.py').read().replace('check08.so','check09.so'))
def perm(x):
 a=obj(x)
 lib.krakken_permute_scalar(a)
 w=N(bytes(a))
 assert w==N(trace(x,8)[1024:])
 return w
def rankset(vs):
 p={}
 for x in vs:add(p,x)
 return len(p)
x=0;P={};h=hashlib.sha256()
for i in range(1,2201):
 x=perm(x)
 h.update(raw(x))
 add(P,x)
 if i>=2044:print('orbit',i,len(P))
 if len(P)==2048:break
print('hash',h.hexdigest())
print('fixed origin missing',2048-len(P))
def pad(m):return N(m+b'\x06')^(128<<1272)
def message(m):
 buf=c.create_string_buffer(161)
 lib.krakken_hash_scalar(buf,161,m,len(m))
 return buf.raw
def Q(w):return sum(((w>>(64*(7*i%32)+[11,18,11,30][i%4]))&1)<<i for i in range(32))
for n in (1,2):
 vals=[Q(real(pad(raw(i,n)),1)) for i in range(256**n)]
 for d in (range(1,256) if n==1 else [1,256,257,65535]):
  hist=collections.Counter(v^vals[i^d] for i,v in enumerate(vals))
  print('proj',n,d,len(hist),max(hist.values()))
# parity equations on full permutation graph along the first zero-absorption orbit
x=0;P={}
for i in range(4200):
 y=perm(x)
 add(P,x|(y<<2048)|(1<<4096))
 x=y
print('full graph affine',len(P)-1,flush=True)
assert len(P)==4097
P={}
for i in range(3456):
 m=hashlib.shake_128(b'09'+raw(i,4)).digest(159)
 w=perm(pad(m))
 v=message(m)
 assert v==raw(w)[:160]+raw(perm(w))[:1]
 add(P,N(m)|(w<<1272)|(1<<3320))
print('159 graph affine',len(P)-1)
assert len(P)==3321

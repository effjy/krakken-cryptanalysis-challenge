exec(open('experiments/activity10.py').read().split('for y in range(4):')[0])
def op(base,d):
 return sum(bool(v) for v in raw(C(L(base))^C(L(base^d))))
for n in range(1,9):
 pad=(6<<(8*n))^(128<<1272)
 print('test',n,min((op(pad^a,d),a,d) for d in [8,16,4,32,2] for a in range(256)))
V=[]
for i in [0,1]:
 for x in range(1,256):
  z=x
  for y in range(4):z|=x<<(64*(28+y))|((x>>1)|(i<<7))<<(64*(4+y))
  V.append(post(z))
def shift(w,j):
 a=raw(w);return N(b''.join(a[i+8-j:i+8]+a[i:i+8-j] for i in range(0,256,8)))
M=[set(mask(shift(v,j)) for v in V) for j in range(8)]
best=128
for i,j in [(1,2),(1,3),(1,4),(2,4),(2,5)]:
 for a in M[0]:
  for b in M[i]:
   if (a|b).bit_count()>=best:continue
   best=min(best,min((a|b|c).bit_count() for c in M[j]))
print('triple',best)

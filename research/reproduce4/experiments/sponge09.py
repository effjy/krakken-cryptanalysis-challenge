exec(open('experiments/controls09.py').read().split("print('round translations'")[0])
def H(m,n):
 b=c.create_string_buffer(n)
 lib.krakken_hash_scalar(b,n,m,len(m))
 return b.raw
def sample():
 for i in range(3456):
  m=hashlib.shake_128(b'09'+raw(i,4)).digest(159)
  yield N(m)|(N(H(m,160))<<1272)|(1<<2552)
print('observed augmented rank',rank_hi(sample()))
for n in range(160):
 m=hashlib.shake_128(b'prefix'+bytes([n])).digest(n)
 block=bytearray(160);block[:n]=m;block[n]^=6;block[-1]^=128
 w=real(N(block),8)
 after=real(w^N(block),8)
 assert H(m,321)==raw(w)[:160]+raw(real(w,8))[:160]+raw(real(real(w,8),8))[:1]
 assert H(bytes(block)+m,160)==raw(after)[:160]
 for k in [1,32,159,160,161]:
  assert H(m,k)==H(m,321)[:k]
print('prefix and extended transcript controls',160)

exec(open('experiments/domain07.py').read().split('def row')[0])
def inverse(v):
 a=obj(v)
 for _ in range(15):lib.pi_scalar(a)
 for _ in range(63):lib.rho_scalar(a)
 for _ in range(7):lib.tentacle_mds_scalar(a)
 # invert M^8 by repeated multiplication by the same scalar to exponent 254
 for _ in range(8*254):lib.tentacle_mds_scalar(a)
 lib.theta_scalar(a)
 x=N(bytes(a))
 assert L(x)==v
 return x
def proj(x):return sum((x>>(64*(7*i%32)+[11,18,11,30][i%4])&1)<<i for i in range(32))
def pair(v):return (v<<(8*206))|(v<<(8*(206^36)))
delta=inverse(pair(244));cols=[inverse(pair(1<<b)) for b in range(8)]
print('capacity weight',(delta>>1280).bit_count(),'difference',hex(delta))
count=0
for v in range(256):
 x=0
 for b,t in enumerate(cols):
  if v>>b&1:x^=t
 assert L(x)==pair(v)
 count+=proj(real(x,1)^real(x^delta,1))==0xff00ff00
print('count',count)
assert count==48

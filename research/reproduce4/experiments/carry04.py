exec(open('experiments/check04.py').read().split('P={};bs=[]')[0])
p=F(C(L(x))^C(L(x^d)))
a,b=[(p>>(64*j))%(1<<64) for j in [25,27]]
f=b^(b>>17)
print('word differences',hex(a),hex(b),hex(f))
def second(i,j,k):return (j+i+k)%4
assert (a%4,b%4,f%4)==(3,3,3)
for i in range(4):
 for j in range(4):
  for k in range(4):
   assert (second(i,j,k)^second(i^3,j^3,k^3))>>1==0
print('64 low-bit cases passed')
assert (27*7%32)*64+19+11+1==1887
assert not (mask>>1887)&1
print('new bit',1887,(real(x,1)^real(x^d,1))>>1887&1)
mm=vv=0
for j in range(32):
 if j&2:continue
 a,b=[p>>(64*t)&((1<<64)-1) for t in [j,j+2]]
 f=b^(b>>17)
 for h in range(64):
  if (a|f)% (1<<h):break
  for t,active,y in [(j,0,a^f),(j+2,b|(a^f)|((a^f)<<31),b^a^f^((a^f)<<31))]:
   if active%(1<<h):continue
   idx=64*(7*t%32)+(h+[11,18,11,30][t%4])%64
   mm|=1<<idx;vv|=((y>>h)&1)<<idx
assert (mm,vv)==(mask,val)
print('90 mask and values independently reconstructed')

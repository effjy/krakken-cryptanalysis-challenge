exec(open('experiments/short06.py').read().split('for n in (1,2):')[0].replace("exec(open('experiments/stability06.py').read().split('def byte')[0])",open('experiments/stability06.py').read().split('def byte')[0]).replace('check06.so','check07.so'))
def row(y,a,b,c=0,e=0):
 return ((e<<1792)|(c<<512)|(b<<256)|a)<<(64*y)
def post(t):return apply(t,'tentacle_mds_scalar','rho_scalar','pi_scalar')
for y in range(4):
 for v in (12,13):
  print('single',y,v,cost(post(row(y,0,v))))
def scores(y,c):
 A=[post(row(y,a,0,c)) for a in range(256)]
 B=[post(row(y,0,b)) for b in range(256)]
 def cheap(w):
  mask=int.from_bytes(bytes([255]*32+[0]*32)*4,'little')
  w=((w&mask)|((w>>288)&mask&int.from_bytes(bytes([255]*4+[0]*4)*32,'little'))|((w>>224)&mask&int.from_bytes(bytes([0]*4+[255]*4)*32,'little')))
  for t in [1,2,4]:w|=w>>t
  return (w&int.from_bytes(bytes([1])*256,'little')).bit_count()
 return [cheap(a^b) for a in A for b in B]
for c in (6,):
 s=[scores(y,c) for y in range(4)]
 for i,j in itertools.combinations(range(4),2):
  for h in (0,1):
   print('pair',i,j,c,h,min((s[i][t]+s[j][t^(12 if j==3 else 0)^h],t//256,t%256) for t in range(65536)))
for y in range(4):
 for t in (12,13):print('last',y,t,min((cost(post(row(y,0,b,t))),b) for b in range(256)))
for m in [*range(32,40),*range(72,96),*range(120,128)]:
 j=m%8
 if m<40:d=sum(5<<(8*j+64*y) for y in range(4))|(6<<(8*m))
 else:
  if m<88:t=(row(1,14,2,6)|row(0 if m<80 else 2,14,2,6))<<(8*j)
  elif m<96:t=row(1,0,12)<<(8*j)
  else:t=row(1,0,0,12)<<(8*j)
  d=apply(t,'theta_scalar')
 assert d>>(8*m)==6
 print('witness',m,check(d),hex(d))

exec(open('experiments/verify10.py').read().split('R={};G={}')[0].replace('check10.so','check12.so'))
for direction in ('forward','inverse'):
 p={}
 for offset in (0,18,36):
  a=[]
  for j in range(1<<18):
   x=j<<offset
   if direction=='forward':v=N(trace(x,8)[1024:])
   else:v=back(x)
   if j%4096==0:assert (real(x,8)==v if direction=='forward' else real(v,8)==x)
   a.append(v)
  for i in range(17,-1,-1):
   for k in range(0,len(a),2<<i):
    for j in range(k,k+(1<<i)):a[j+(1<<i)]^=a[j]
  print(direction,offset,hashlib.sha256(b''.join(map(raw,a))).hexdigest())
  q={}
  for i,v in enumerate(a):
   if i.bit_count()>=15:rank_hi(p,v)
   if i.bit_count()>=14:rank_hi(q,v)
  print('individual >=14, pooled >=15',len(q),len(p))
  assert len(q)==2048
 assert len(p)==2048

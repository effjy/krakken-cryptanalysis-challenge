exec(open('experiments/continue03.py').read().split('bs=kernel')[0])
h=pack(butterfly(z))
v=[route(pressure(t)^pressure(t^h)) for t in [int.from_bytes(hashlib.shake_128(bytes([i])).digest(256),'little') for i in range(256)]]
m=reduce(int.__or__,[u^v[0] for u in v])^((1<<2048)-1)
for i in range(32):
 if i%4<2:
  def un(t,j):return rot(words(t)[7*j%32],-[11,18,11,30][j%4])
  print(i,*[hex(words(h)[j]&65535) for j in [i,i+2]],*[hex(un(t,j)) for t in [mask,m] for j in [i,i+2]])
for i in range(32):
 if i%4<2:
  w=prefix(route(pressure(0)^pressure(1<<(64*i+63))))
  c=pc(w)
  print(i,len(cells(w)),rank(c),hex(reduce(int.__or__,c)))
def visible(w):return pack([words(w)[i] for i in [0,2,5,7,21,23,28,30]])
def span(w):
 for k,v in cells(w).items():
  p,q=v&255,v>>8
  for j in ([k] if p!=q else [])+[k^36]:
   for b in R:yield visible(pack(butterfly(1<<(8*j+b))))
for i in range(0,32,4):
 w=prefix(route(pressure(0)^pressure(1<<(64*i+63))))
 print('visible',i,rank(list(span(w))))

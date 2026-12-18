exec(open('experiments/base08.py').read())
for x,y in [(0x06030003,0),(0x0679d90a,2),(0x061832f717,0),(0x06260b5369,2)]:
 for j in range(8):
  d=theta((row(y,x)|row(1,x))<<(8*j))
  m=(d.bit_length()-1)//8
  assert d>>(8*m)==6
  print('witness',m,score(d),hex(d))
d=theta(row(1,12<<24))
assert d>>(8*152)==6 and score(d)==6
print('witness',152,6,hex(d))

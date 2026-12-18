import re
s=bytes(int(v,16) for v in re.findall('0x..',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0]))
assert sorted(s)==list(range(256))
inv=[s.index(x) for x in range(256)]
for d in range(1,256):
 y={inv[x]^inv[x^d] for x in range(256)}
 assert len(y)==127
 for mask in range(1,256):
  assert len({(mask&v).bit_count()%2 for v in y})==2
print('All 255 nonzero inverse derivatives have support 127 and full affine span')

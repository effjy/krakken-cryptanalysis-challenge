exec(open('experiments/degree11.py').read().split('def examine')[0])
a=[H(bytes([i]),33) for i in range(256)]
for w in range(254,265):
 B={}
 for j in range(w):add(B,sum(((x>>j)&1)<<i for i,x in enumerate(a)))
 print(w,len(B))
 if w==256:
  for affine in (False,True):
   if affine:add(B,(1<<256)-1)
   valid=[]
   for k in range(256):
    target=sum(((i&k).bit_count()%2)<<i for i in range(256))
    if not add(B.copy(),target):valid.append(k)
   print('affine',affine,'rank',len(B),'representable masks',len(valid),'singletons',[i for i in range(8) if (1<<i) in valid])
   print('constraints',[hex(i) for i in range(1,256) if all((v&i).bit_count()%2==0 for v in valid)])

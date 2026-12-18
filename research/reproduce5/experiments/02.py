import subprocess,sys,hashlib
assert sys.byteorder=='little'
def rank(rows):
    piv={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in piv:
                piv[k]=x
                break
            x ^= piv[k]
    return len(piv)
def get(path,n,w):
    raw=subprocess.check_output([path])
    assert len(raw)==n*w
    print(hashlib.sha256(raw).hexdigest())
    return [int.from_bytes(raw[i:i+w],'little') for i in range(0,len(raw),w)]
orbit=get(sys.argv[1],2050,256)
print('orbit rank',rank(orbit))
raw=subprocess.check_output([sys.argv[2]])
print('G01 stream',hashlib.sha256(raw).hexdigest())
assert len(raw)==131072+96*65536
a=[int.from_bytes(raw[i:i+96],'little') for i in range(131072,len(raw),96)]
rows=[x*2+1 for x in a]
for i,x in enumerate(orbit):
    rows.append((x>>1280)*2+1+((orbit[i-1]>>1280)<<769 if i else 0))
print('capacity graph augmented rank',rank(rows[0:900]+rows[65536:]))
for width in (() if len(sys.argv)>4 else (10,11,12)):
    low=65536
    for shift in range(769-width):
        counts=[0]*(1<<width)
        for x in a:
            counts[(x>>shift)&((1<<width)-1)]+=1
        low=min(low,min(counts))
    print('window width and minimum multiplicity',width,low)
images=get(sys.argv[3],2112,256)
full=[1+(y<<1)+(x<<2049) for x,y in zip([0]+orbit,orbit)]
full.extend(1+(y<<1)+(((1<<i) if i<2048 else i+10000)<<2049) for i,y in enumerate(images))
print('full graph augmented rank',rank(full))
# Consistency of prescribed capacity colours along every sampled edge.
colour={0:0}
def mark(x,c):
    assert colour.setdefault(x,c)==c
for i in range(768):
    mark(1<<i,0)
for x in a:
    mark(x,1)
for i,x in enumerate(orbit):
    mark(x>>1280,(i+1)%2)
for x in images:
    mark(x>>1280,1)
print('consistent colours, counts 0 and 1',len(colour)-sum(colour.values()),sum(colour.values()))

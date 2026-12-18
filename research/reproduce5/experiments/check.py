import subprocess,sys,hashlib,re,collections
assert sys.byteorder=='little'
s=bytes(int(x,16) for x in re.findall(r'0x..',open('krakken.h').read().split('ABYSSAL_SBOX[256] = {')[1].split('}')[0]))
assert sorted(s)==list(range(256))
print('DDT max',max(max(collections.Counter(s[x]^s[x^a] for x in range(256)).values()) for a in range(1,256)))
def rank(rows):
    b={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in b:
                b[k]=x
                break
            x^=b[k]
    return len(b)
data=subprocess.check_output([sys.argv[1]])
print('raw sha256',hashlib.sha256(data).hexdigest())
def words(d,w):
    return [int.from_bytes(d[i:i+w],'little') for i in range(0,len(d),w)]
assert len(data)==512*256+65536*96
print('MDS rank',rank(words(data[:131072],256)))
a=words(data[131072:],96)
print('distinct nonzero',len(set(a)-{0}))
print('augmented ranks',collections.Counter(rank(x*2+1 for x in a[i:i+800]) for i in range(0,64800,800)))

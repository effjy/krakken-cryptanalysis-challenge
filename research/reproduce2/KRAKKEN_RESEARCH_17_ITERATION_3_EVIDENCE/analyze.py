import os, json, math, pathlib
from scipy.stats import binomtest
N=4160; B=256

def rand(): return int.from_bytes(os.urandom(B),'little')
def chunks(b, size): return (b[i:i+size] for i in range(0,len(b),size))
def rank(rows, low=False):
    piv={}
    for x in rows:
        while x:
            k=(x&-x).bit_length()-1 if low else x.bit_length()-1
            if k in piv: x^=piv[k]
            else: piv[k]=x; break
    return len(piv)
def summarize(rows, audit=False):
    d=[x for x,y in rows]; e=[y for x,y in rows]; j=[x|(y<<2048) for x,y in rows]
    ar=lambda a,w: rank((v|(1<<w) for v in a))
    out={'D_zero':d.count(0),'E_zero':e.count(0),'D_bit0_ones':sum(x&1 for x in d),'E_bit0_ones':sum(x&1 for x in e),'D_aug_rank':ar(d,2048),'E_aug_rank':ar(e,2048),'joint_aug_rank':ar(j,4096),'D_mean_weight':sum(x.bit_count() for x in d)/N,'E_mean_weight':sum(x.bit_count() for x in e)/N}
    for k in ['D','E']:out[k+'_p']=float(binomtest(out[k+'_bit0_ones'],N).pvalue)
    if audit: assert rank((v|(1<<4096) for v in j),True)==out['joint_aug_rank']
    return out

def reference(targets):
    f={}; inv={}; data=[]; extra=0
    for ys in targets:
        xs=[]
        for y in ys:
            if y not in inv:
                x=rand()
                while x in f:x=rand()
                f[x]=y;inv[y]=x
            xs.append(inv[y])
        x=xs[0]^xs[1]^xs[2]
        if x not in f:
            y=rand()
            while y in inv:y=rand()
            f[x]=y;inv[y]=x
        else:extra+=1
        data.append((x^xs[3],f[x]^ys[3]))
    return data,extra

def pairs(raw):return [(int.from_bytes(z[:B],'little'),int.from_bytes(z[B:],'little')) for z in chunks(raw,2*B)]
result=[]
with open('targets.bin','rb') as t,open('actual.bin','rb') as a,open('ideal.bin','wb') as out:
    for depth in range(1,9):
        tr=t.read(N*4*B); raw=a.read(N*2*B); assert len(tr)==N*4*B and len(raw)==N*2*B
        targets=[tuple(int.from_bytes(z,'little') for z in chunks(q,B)) for q in chunks(tr,4*B)]
        assert len(set(x for ys in targets for x in ys))==4*N
        actual=pairs(raw); ideal,extra=reference(targets)
        for d,e in ideal:out.write(d.to_bytes(B,'little')+e.to_bytes(B,'little'))
        r={'depth':depth,'actual':summarize(actual,depth==8),'ideal':summarize(ideal,depth==8),'ideal_bridge_cached':extra}; assert r['actual']['D_zero']==r['actual']['E_zero'];result.append(r); print(json.dumps(r),flush=True)
    assert not t.read(1) and not a.read(1)
pathlib.Path('results.json').write_text(json.dumps(result,indent=2)+'\n')

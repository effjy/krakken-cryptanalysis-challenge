"""Independent direct row checks and statistical summaries. No randomness consumed."""
from pathlib import Path
import csv, json, math, statistics
import numpy as np
from scipy.stats import binom
root=Path(__file__).resolve().parent
out={}
for k,expected in [(17,32),(22,1)]:
    n=1<<k
    raw=np.fromfile(root/f'refs{k}.bin',dtype=np.uint8).reshape(-1,n)
    rows=list(csv.DictReader(open(root/f'refs{k}.csv')))
    assert len(raw)==len(rows)==expected
    ix=np.arange(n,dtype=np.int32)
    checks=0
    for j,(y,r) in enumerate(zip(raw,rows),1):
        assert int(r['trial'])==j
        for key in ['min_delta','max_delta','tv_delta','fixed1','fixed3','fixedlast']:
            d=int(r[key]) if key in r else {'fixed1':1,'fixed3':3,'fixedlast':n-1}[key]
            h=np.bincount(y ^ y[ix^d],minlength=256)
            assert h.sum()==n and np.all(h%2==0) and h.min()>=int(r['min']) and h.max()<=int(r['max'])
            l1=int(abs(h-n//256).sum()); assert l1<=int(r['max_l1'])
            if key=='min_delta': assert h.min()==int(r['min'])
            if key=='max_delta': assert h.max()==int(r['max'])
            if key=='tv_delta': assert l1==int(r['max_l1'])
            checks+=1
    observed={17:{'R1':[356,698,7976],'R2':[344,692,7868],'R8':[344,690,7960]},22:{'R8':[15308,17464,46884]}}[k]
    metrics={}
    for key in ['min','max','max_l1']:
        vals=[int(r[key]) for r in rows]
        metrics[key]={'min':min(vals),'max':max(vals),'median':statistics.median(vals),'mean':statistics.mean(vals)}
    ranks={}
    for r,vs in observed.items():
        ranks[r]={}
        for key,v in zip(['min','max','max_l1'],vs):
            vals=[int(rr[key]) for rr in rows]; le=sum(z<=v for z in vals); ge=sum(z>=v for z in vals)
            ranks[r][key]={'value':v,'refs_le':le,'refs_ge':ge,'descriptive_two_sided_rank_p':min(1,2*(1+min(le,ge))/(expected+1))}
    m=n//2;p=1/256;cells=(n-1)*256;lo,hi,_=observed['R8'];lower=float(binom.cdf(lo//2,m,p)); upper=float(binom.sf(hi//2-1,m,p))
    out[str(k)]={'refs':expected,'cells_per_ref':cells,'cells_total':expected*cells,'direct_histogram_checks':checks,'metrics':metrics,'ranks':ranks,'analytic':{'mean':n//256,'sd':2*math.sqrt(m*p*(1-p)),'fixed_row_mean_tv':float((1-p)*binom.pmf(m//256,m-1,p)),'p_cell_le_observed_min':lower,'p_cell_ge_observed_max':upper,'expected_count_le':cells*lower,'expected_count_ge':cells*upper}}
print(json.dumps(out,indent=2))

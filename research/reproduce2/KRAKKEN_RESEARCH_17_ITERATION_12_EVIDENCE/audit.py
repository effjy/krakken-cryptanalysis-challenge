import hashlib, json, pathlib, zipfile, re, sys, math
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '/mnt/data')
h=lambda b:hashlib.sha256(b).hexdigest()
def hf(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
ledger=(root/'KRAKKEN_RESEARCH_17.md').read_bytes()
# Match prior ledger commitments to exact line-boundary prefixes, incrementally.
prefixes={}; ctx=hashlib.sha256(); size=0
for line in ledger.splitlines(keepends=True):
 ctx.update(line);size+=len(line);prefixes[ctx.hexdigest()]=size
archives=[]; sources={'krakken.c': '4d659644c80b6ed0aabbce77d6aad6e6f851a90ec536a2131a412b8ac48eccc6','krakken.h':'83f891b688575c0ed6020dd186b35495e577c203ba418cd80981e49a96236a2c'}
assert all(hf(root/f)==v for f,v in sources.items())
for i in range(1,12):
 p=root/('KRAKKEN_RESEARCH_17_EVIDENCE.zip' if i==1 else f'KRAKKEN_RESEARCH_17_ITERATION_{i}_EVIDENCE.zip')
 with zipfile.ZipFile(p) as z:
  names=z.namelist(); m=next(n for n in names if n.endswith('SHA256SUMS')); base=pathlib.PurePosixPath(m).parent
  records=[]; errors=[]
  for line in z.read(m).decode().splitlines():
   if not line.strip():continue
   digest, name=line.split(maxsplit=1); name=name.lstrip('*'); key=str(base/pathlib.PurePosixPath(name));
   try:
    with z.open(key) as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
    if actual!=digest:errors.append(key+' mismatch')
   except KeyError:errors.append(key+' missing')
   records.append(key)
  src={pathlib.PurePosixPath(n).name:h(z.read(n)) for n in names if pathlib.PurePosixPath(n).name in sources}
  assert all(sources[k]==v for k,v in src.items()),(i,src)
  prior=next((n for n in names if n.endswith('PRIOR_LEDGER.sha256')),None)
  priorhash=z.read(prior).decode().split()[0] if prior else None
  # SHA-256 and ZIP CRC checked for manifested files; read remaining entries for CRC as well.
  for n in set(names)-set(records):
   with z.open(n) as f:
    while f.read(1024*1024):pass
  a=dict(iteration=i,archive=p.name,sha256=hf(p),bytes=p.stat().st_size,manifest_entries=len(records),errors=errors,source_matches=src,prior_ledger_hash=priorhash,prior_prefix_bytes=prefixes.get(priorhash),zip_crc='PASS')
  archives.append(a); print(i,len(records),errors,'prefix',a['prior_prefix_bytes'],flush=True)
result=dict(sources=sources,ledger_inputs={f'KRAKKEN_RESEARCH_{i:02d}.md':hf(root/f'KRAKKEN_RESEARCH_{i:02d}.md') for i in range(1,17)},archives=archives,ideal_bound_exponents={str(k):2*k-767 for k in [64,128,192,256]},zero_event_upper95={str(n):-math.expm1(math.log(.05)/n) for n in [1024,2304,4096,4160]},rank_failure_upper_exponents={f"{m}x{n}":m+1-n for m,n in [(2048,2304),(4096,4160),(2048,4096)]})
print(json.dumps(result,indent=2),file=open(pathlib.Path(__file__).parent/'AUDIT.json','w'))
assert not any(a['errors'] for a in archives)
assert all(a['prior_prefix_bytes'] for a in archives if a['prior_ledger_hash'])

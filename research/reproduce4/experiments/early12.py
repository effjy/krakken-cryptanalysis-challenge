import hashlib,subprocess,time
for name in 'study field04 algebra05 carry05 pressure06 arith07 composition07'.split():
 start=time.monotonic()
 src=open('experiments/'+name+'.py').read().replace('experiments/scalar.so','experiments/check12.so')
 result=subprocess.run(['python3','-B','-'],input=src.encode(),stdout=subprocess.PIPE,check=True).stdout
 old=open('evidence/'+('results' if name=='study' else name)+'.txt','rb').read()
 print(name,round(time.monotonic()-start,3),len(result),hashlib.sha256(result).hexdigest(),result==old,flush=True)
 assert result==old

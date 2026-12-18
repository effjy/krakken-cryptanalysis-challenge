set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang --version | head -1
clang -O3 -pthread -I. -x c - krakken.c -o "$d/short" <<'C'
#include "krakken.h"
#include <stdio.h>
int main(void){
 uint8_t m[2],h[32];
 for(int n=0;n<=2;n++)for(int i=0;i<(1<<(8*n));i++){
  m[0]=i&255;m[1]=i>>8;
  krakken_hash_scalar(h,32,m,n);
  if(fwrite(h,1,32,stdout)!=32)return 1;
 }
 return fflush(stdout)!=0;
}
C
"$d/short" >"$d/h"
python3 - "$d/h" <<'PY'
import hashlib,sys
h=open(sys.argv[1],'rb').read()
assert len(h)==65793*32
print('short digest commitment',hashlib.sha256(h).hexdigest())
for w in (6,8,32):
 print('bytes, distinct',w,len({h[i:i+w] for i in range(0,len(h),32)}))
PY

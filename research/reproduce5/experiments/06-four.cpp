#include <cstdint>
#include <cstdio>
#include <cassert>
#include <random>
#include <algorithm>
using U=__uint128_t;
U rows[2048],cell[128][16],pivot[128];
int chosen[64];
long total[5];
int high(U x){
 uint64_t h=x>>64;
 return h?127-__builtin_clzll(h):63-__builtin_clzll((uint64_t)x);
}
void visit(int start,int depth){
 for(int i=start;i<128;i++){
  int n=16*depth;
  for(U x:cell[i]){
   while(x){
    int k=high(x);
    if(!pivot[k]){pivot[k]=x;chosen[n++]=k;break;}
    x^=pivot[k];
   }
   assert(x);
  }
  ++total[depth+1];
  if(depth<3)visit(i+1,depth+1);
  while(n>16*depth)pivot[chosen[--n]]=0;
 }
}
int main(){
 std::mt19937_64 gen(606);
 for(int i=0;i<1272;i++){
  uint64_t a[32];
  assert(fread(a,8,32,stdin)==32);
  U v=gen();v=(v<<64)|gen();
  for(int j=0;j<2048;j++)if(a[j/64]>>(j%64)&1)rows[j]^=v;
 }
 for(int i=0;i<128;i++){
  int a=64*(8*(i/32)+(i/8)%4)+8*(i%8);
  int b=64*(8*(i/32)+(i/8)%4+4)+8*((i%8)^4);
  std::copy_n(rows+a,8,cell[i]);std::copy_n(rows+b,8,cell[i]+8);
 }
 visit(0,0);
 for(int i=1;i<=4;i++)printf("%d cells %ld sets rank %d\n",i,total[i],16*i);
 assert(total[4]==10668000);
}

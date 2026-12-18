#include "../krakken.h"
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <string.h>
static uint64_t seed=11;
static uint64_t nextword(void){
 uint64_t x=(seed+=UINT64_C(0x9e3779b97f4a7c15));
 x=(x^(x>>30))*UINT64_C(0xbf58476d1ce4e5b9);
 x=(x^(x>>27))*UINT64_C(0x94d049bb133111eb);
 return x^(x>>31);
}
int main(void){
 for(int h=0;h<=1;h++){
  int n=h?1272:2048,d=1+n+2048+144*143/2,w=(d+63)/64,r=0;
  uint64_t *p=calloc(d*w,8);assert(p);
  for(int i=0;i<d+64;i++){
   uint64_t x[32]={0},z[32],a[256]={0};
   for(int j=0;j<(n+63)/64;j++)x[j]=nextword();
   if(h)((unsigned char*)x)[159]=0x86;
   memcpy(z,x,256);krakken_permute_scalar(z);
   int k=0,b[144];
   #define PUSH(t) do{a[k/64]|=(uint64_t)((t)&1)<<(k%64);k++;}while(0)
   PUSH(1);
   for(int j=0;j<n;j++)PUSH(x[j/64]>>(j%64));
   for(int j=0;j<2048;j++)PUSH(z[j/64]>>(j%64));
   for(int j=0;j<72;j++){
    b[j]=(x[j/64]>>(j%64))&1;b[j+72]=(z[j/64]>>(j%64))&1;
   }
   for(int j=0;j<144;j++)for(int l=0;l<j;l++)PUSH(b[j]&b[l]);
   assert(k==d);
   for(int j=w-1;j>=0;j--)while(a[j]){
    int u=64*j+63-__builtin_clzll(a[j]);
    uint64_t *q=p+u*w;
    if(!q[j]){memcpy(q,a,(j+1)*8);r++;goto done;}
    for(int l=0;l<=j;l++)a[l]^=q[l];
   }
   done:;
  }
  printf("input %d output 2048 window 72+72 rows %d columns %d rank %d\n",n,d+64,d,r);assert(r==d);free(p);
 }
}

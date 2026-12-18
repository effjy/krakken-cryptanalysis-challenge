#include "../krakken.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void){
 for(int h=0;h<=1;h++) for(int j=0;j<4*(h?3400:4200);j++){
  uint64_t x[32]={0};
  size_t n=h?159:256;
  assert(fread(x,1,n,stdin)==n);
  uint8_t out[160];
  if(h){
   krakken_hash_scalar(out,160,(uint8_t*)x,159);
   ((uint8_t*)x)[159]=0x86;
  }
  krakken_permute_scalar(x);
  if(h)assert(!memcmp(out,x,160));
  assert(fwrite(x,8,32,stdout)==32);
 }
}

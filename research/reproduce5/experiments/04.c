#include "../krakken.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static uint64_t prefix[1<<18],keys[1<<18];
static void certify(int n,int limit){
 uint64_t pairs=0;
 for(int d=1;d<limit;d++){
  memset(keys,0,8*n);
  int count=0;
  for(int i=0;i<n;i++) if(i<(i^d)){
   uint64_t z=prefix[i]^prefix[i^d];
   assert(z);
   unsigned slot=z&(n-1);
   while(keys[slot]){
    assert(keys[slot]!=z);
    slot=(slot+1)&(n-1);
   }
   keys[slot]=z;
   count++;
  }
  assert(count==n/2);
  pairs+=count;
 }
 printf("size %d directions %d representatives %llu zero 0 repeated 0\n",n,limit-1,(unsigned long long)pairs);
}
int main(int argc,char **argv){
 assert(argc==2);
 FILE *f=fopen(argv[1],"wb");assert(f);
 const int pos[]={0,19,39,59,79,99,119,158};
 for(int i=0;i<(1<<18);i++){
  uint8_t msg[159]={0},h[32];
  for(int j=0;j<8;j++)msg[pos[j]]=i&(1<<j);
  msg[70]=(i>>8)&255;msg[71]=i>>16;
  krakken_hash_scalar(h,32,msg,159);
  assert(fwrite(h,1,32,f)==32);
  memcpy(&prefix[i],h,8);
 }
 assert(fclose(f)==0);
 certify(1<<14,1<<14);
 certify(1<<18,1<<11);
}

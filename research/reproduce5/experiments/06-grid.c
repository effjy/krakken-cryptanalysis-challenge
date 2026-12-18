#include "../krakken.h"
#include <stdio.h>
#include <assert.h>
#include <string.h>
#include <stdlib.h>
#define N 16384
static uint64_t z[N],prefix[N];
static int w[N];
static void test(uint64_t *y,int count){
 int peak=0,best=0,index=0;
 unsigned long long mask=0;
 for(int j=0;j<count;j++){
  unsigned long long m=j+1;
  if(y==z)assert(scanf("%llx",&m)==1);
  for(int i=0;i<N;i++)w[i]=1-2*__builtin_parityll(m&y[i]);
  for(int h=1;h<N;h*=2)for(int i=0;i<N;i+=2*h)for(int k=i;k<i+h;k++){
   int a=w[k],b=w[k+h];w[k]=a+b;w[k+h]=a-b;
  }
  long long sum=0;
  for(int i=0;i<N;i++){
   sum+=(long long)w[i]*w[i];
   if(abs(w[i])>peak){
    peak=abs(w[i]);best=w[i];mask=m;index=i;
   }
  }
  assert(sum==N*N);
 }
 int check=0;
 for(int i=0;i<N;i++)check+=1-2*(__builtin_parityll(mask&y[i])^__builtin_parity(index&i));
 assert(check==best);
 printf("masks %d peak %d signed %d input %d output %llx\n",count,peak,best,index,mask);
}
int main(int argc,char **argv){
 assert(argc==2);
 FILE *f=fopen(argv[1],"wb");assert(f);
 int pos[]={0,19,39,59,79,99,119,158};
 for(int i=0;i<N;i++){
  uint64_t s[32]={0};
  uint8_t *m=(uint8_t*)s;
  for(int j=0;j<8;j++)m[pos[j]]=i&(1<<j);
  m[70]=i>>8;m[159]=0x86;
  krakken_permute_scalar(s);
  assert(fwrite(s,1,32,f)==32);
  prefix[i]=s[0];
  for(int j=0;j<16;j++)z[i]|=((s[(14*j)%32]>>11)&15)<<(4*j);
 }
 assert(!fclose(f));
 test(prefix,255);
 test(z,1023);
}

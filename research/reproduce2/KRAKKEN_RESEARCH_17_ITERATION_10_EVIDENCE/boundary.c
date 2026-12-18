#include "krakken.h"
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
typedef union {uint64_t w[32];uint8_t b[256];} State;
static void manual(uint8_t *out,size_t len,const uint8_t *m,size_t n){uint8_t pad[800]={0};assert(n<640);memcpy(pad,m,n);size_t plen=(n/160+1)*160;pad[n]=6;pad[plen-1]|=128;State s={0};for(size_t b=0;b<plen;b+=160){for(int j=0;j<160;j++)s.b[j]^=pad[b+j];krakken_permute_scalar(s.w);}while(len){size_t k=len<160?len:160;memcpy(out,s.b,k);out+=k;len-=k;if(len)krakken_permute_scalar(s.w);}}
int main(){uint8_t m[640],a[321],b[321];size_t ls[]={0,1,158,159,160,161,318,319,320,321,478,479,480,481,639},os[]={1,32,159,160,161,320,321};for(size_t j=0;j<sizeof m;j++)m[j]=(uint8_t)(j*173+19);int cnt=0;for(size_t i=0;i<sizeof ls/sizeof*ls;i++)for(size_t j=0;j<sizeof os/sizeof*os;j++){manual(a,os[j],m,ls[i]);krakken_hash_scalar(b,os[j],m,ls[i]);assert(!memcmp(a,b,os[j]));cnt++;}printf("%d padding/squeeze boundary cases passed\n",cnt);State s={0};memcpy(s.b,m,160);krakken_permute_scalar(s.w);State t=s;for(int j=0;j<160;j++)t.b[j]^=s.b[j];for(int j=0;j<160;j++)assert(t.b[j]==0);assert(!memcmp(t.b+160,s.b+160,96));State u=t;krakken_permute_scalar(t.w);krakken_permute_scalar(u.w);assert(!memcmp(t.b,u.b,256));puts("rate cancellation and duplicate branch control passed");}

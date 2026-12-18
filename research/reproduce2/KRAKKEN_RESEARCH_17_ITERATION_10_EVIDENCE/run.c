#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <assert.h>
#include "krakken.h"
typedef union {uint64_t w[32];uint8_t b[256];} State;
int main(int argc,char **argv){int n=argc>1?atoi(argv[1]):2304;FILE *f=fopen("bases.bin","rb"),*o=fopen(argc>2?argv[2]:"actual.bin","wb");assert(f&&o);uint8_t *base=malloc(n*320);assert(fread(base,320,n,f)==(size_t)n);for(int r=1;r<=8;r++){for(int i=0;i<n;i++)for(int j=0;j<2;j++){uint8_t msg[320]; State s={0},t={0},u;memcpy(msg,base+i*320+j*160,160);memcpy(s.b,msg,160);krakken_permute_scalar_rounds(s.w,r);memcpy(msg+160,s.b,160);memcpy(t.b+160,s.b+160,96);krakken_permute_scalar_rounds(t.w,r);u=t;u.b[0]^=6;u.b[159]^=128;krakken_permute_scalar_rounds(u.w,r);assert(fwrite(s.b,256,1,o)==1);assert(fwrite(t.b,256,1,o)==1);assert(fwrite(u.b,256,1,o)==1);if(r==8&&i<32){uint8_t h[321];krakken_hash_scalar(h,321,msg,320);assert(!memcmp(h,u.b,160));State v=u;krakken_permute_scalar(v.w);assert(!memcmp(h+160,v.b,160));krakken_permute_scalar(v.w);assert(h[320]==v.b[0]);}}fprintf(stderr,"depth %d complete\n",r);}fclose(o);free(base);fclose(f);}

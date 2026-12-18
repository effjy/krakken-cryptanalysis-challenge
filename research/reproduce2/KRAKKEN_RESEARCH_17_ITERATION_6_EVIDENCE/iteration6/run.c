#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"
void theta_scalar(uint64_t*);void tentacle_mds_scalar(uint64_t*);void rho_scalar(uint64_t*);void pi_scalar(uint64_t*);void chi_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
void prefix(uint64_t*x){theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);}
static uint64_t rot32(uint64_t a){return (a<<32)|(a>>32);}
static unsigned wtbytes(uint64_t a){unsigned n=0;for(int i=0;i<8;i++)n+=((a>>(8*i))&255)!=0;return n;}
static unsigned chi_pair(uint64_t*x,uint64_t*y){unsigned n=0;for(int i=0;i<32;i++)if((i&4)==0)n+=wtbytes(x[i]^y[i]^rot32(x[i+4]^y[i+4]));chi_scalar(x);chi_scalar(y);for(int i=0;i<32;i++)if(i&4)n+=wtbytes(x[i]^y[i]);return n;}
static void tail(uint64_t*x,int r){butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):4096;init_rc_vectors();FILE*d=fopen("delta.bin","rb"),*f=fopen("bases.bin","rb"),*o=fopen("defects.bin","wb"),*a=fopen("activity.bin","wb");uint64_t delta[32]={0};if(!d||!f||!o||!a||fread(delta,1,159,d)!=159)abort();for(int panel=0;panel<2;panel++){if(fseek(f,(long)panel*4096*159,SEEK_SET))abort();for(int k=0;k<n;k++){uint64_t x[32]={0},y[32],z[32],u[32];if(fread(x,1,159,f)!=159)abort();((unsigned char*)x)[159]=0x86;for(int j=0;j<32;j++)y[j]=x[j]^delta[j];memcpy(z,x,256);memcpy(u,y,256);for(int r=0;r<8;r++){prefix(x);prefix(y);uint16_t count=chi_pair(x,y);if(panel==1&&r==0&&count!=5)abort();tail(x,r);tail(y,r);uint64_t diff[32];for(int j=0;j<32;j++)diff[j]=x[j]^y[j];if(fwrite(diff,1,256,o)!=256||fwrite(&count,2,1,a)!=1)abort();}if(k==0){uint8_t h[32];krakken_hash_scalar(h,32,(uint8_t*)z,159);if(memcmp(h,x,32))abort();krakken_hash_scalar(h,32,(uint8_t*)u,159);if(memcmp(h,y,32))abort();}}}fclose(d);fclose(f);fclose(o);fclose(a);return 0;}

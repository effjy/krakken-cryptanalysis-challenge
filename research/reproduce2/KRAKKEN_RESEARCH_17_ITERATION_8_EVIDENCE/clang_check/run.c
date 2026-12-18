#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"
void theta_scalar(uint64_t*);void tentacle_mds_scalar(uint64_t*);void rho_scalar(uint64_t*);void pi_scalar(uint64_t*);void chi_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
static uint64_t rotr(uint64_t x,unsigned n){return (x>>n)|(x<<(64-n));}
static void prefix(uint64_t*s){theta_scalar(s);tentacle_mds_scalar(s);rho_scalar(s);pi_scalar(s);chi_scalar(s);butterfly_diffusion_scalar(s);}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):65536;init_rc_vectors();FILE*f=fopen("messages.bin","rb"),*o=fopen("profiles.bin","wb");if(!f||!o)abort();for(int t=0;t<n;t++){uint64_t s[32]={0},base[32];uint8_t rec[9][16];if(fread(s,1,159,f)!=159)abort();((uint8_t*)s)[159]=0x86;memcpy(base,s,256);for(int r=0;r<8;r++){prefix(s);if(r==0)for(int j=0;j<16;j++){int i=4*(j/2)+j%2,k=i+2;rec[0][j]=(s[i]&15)|((s[k]&15)<<4);}pressure_arx_scalar(s);beta_iota_scalar(s,r);ink_cloud_shuffle(s);for(int j=0;j<16;j++){int h=j%2,i=4*(j/2)+h,k=i+2;uint64_t A=rotr(s[(7*i)&31],11)^rc_get(r)[i],C=rotr(s[(7*k)&31],11)^rc_get(r)[k];if(h){A=rotr(A,7);C=rotr(C,19);}rec[r+1][j]=(A&15)|((C&15)<<4);}if(t<32){uint64_t check[32];memcpy(check,base,256);krakken_permute_scalar_rounds(check,r+1);if(memcmp(check,s,256))abort();} }if(t<32){uint8_t h[32];krakken_hash_scalar(h,32,(uint8_t*)base,159);if(memcmp(h,s,32))abort();}if(fwrite(rec,1,sizeof rec,o)!=sizeof rec)abort();}fclose(f);fclose(o);fprintf(stderr,"PASS %d messages, %d primary rounds\n",n,n*8);return 0;}

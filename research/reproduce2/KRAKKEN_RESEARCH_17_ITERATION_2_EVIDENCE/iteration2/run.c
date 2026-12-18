#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"
void theta_scalar(uint64_t*);void tentacle_mds_scalar(uint64_t*);void rho_scalar(uint64_t*);void pi_scalar(uint64_t*);void chi_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
static void step(uint64_t *x,int r){theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);chi_scalar(x);butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);}
static uint64_t rot(uint64_t x){return (x<<32)|(x>>32);}
static void rd(FILE*f,void*p,size_t n){if(fread(p,1,n,f)!=n)abort();}
static void wr(FILE*f,void*p,size_t n){if(fwrite(p,1,n,f)!=n)abort();}
int main(void){init_rc_vectors(); FILE*f=fopen("cube_bases.bin","rb"),*o=fopen("cube_sums.bin","wb");if(!f||!o)abort();uint64_t b[32],x[32],y[32],s[8][32];for(int i=0;i<32;i++){rd(f,b,256);memset(s,0,sizeof s);for(int j=0;j<4096;j++){memcpy(x,b,256);x[0]=(x[0]&~4095ULL)|j;uint64_t orig[32];memcpy(orig,x,256);for(int r=0;r<8;r++){step(x,r);if(i==0&&j<16){memcpy(y,orig,256);krakken_permute_scalar_rounds(y,r+1);if(memcmp(x,y,256))abort();}for(int w=0;w<32;w++)s[r][w]^=x[w];}if(i==0&&j<16){uint8_t h[32];krakken_hash_scalar(h,32,(uint8_t*)orig,159);if(memcmp(h,x,32))abort();}}wr(o,s,sizeof s);}fclose(f);fclose(o);fprintf(stderr,"cubes complete; 128 prefix and 16 hash checks passed\n");f=fopen("rx_bases.bin","rb");o=fopen("rx_defects.bin","wb");if(!f||!o)abort();uint64_t gamma[8][32];for(int r=0;r<8;r++){const uint64_t*c=rc_get(r);for(int w=0;w<32;w++)gamma[r][w]=c[w]^rot(c[w]);ink_cloud_shuffle(gamma[r]);}for(int i=0;i<16384;i++){rd(f,x,256);for(int w=0;w<32;w++)y[w]=rot(x[w]);for(int r=0;r<8;r++){step(x,r);step(y,r);for(int w=0;w<32;w++)b[w]=y[w]^rot(x[w])^gamma[r][w];wr(o,b,256);}}fclose(f);fclose(o);fprintf(stderr,"RX complete\n");return 0;}

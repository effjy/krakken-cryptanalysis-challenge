#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"
void theta_scalar(uint64_t*);void tentacle_mds_scalar(uint64_t*);void rho_scalar(uint64_t*);void pi_scalar(uint64_t*);void chi_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
static void round1(uint64_t*x,int r){theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);chi_scalar(x);butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):2304;init_rc_vectors(); FILE *f=fopen("bases.bin","rb"),*d=fopen("directions.bin","rb"),*o=fopen("actual.bin","wb");if(!f||!d||!o)abort();uint64_t dirs[4][32]={{0}};for(int i=0;i<4;i++)if(fread(dirs[i],1,159,d)!=159)abort();for(int p=0;p<3;p++){int k=p+2;if(fseek(f,p*2304L*159,SEEK_SET))abort();for(int j=0;j<n;j++){uint64_t base[32]={0},state[16][32],sums[8][32]={{0}};if(fread(base,1,159,f)!=159)abort();((uint8_t*)base)[159]=0x86;for(int t=0;t<(1<<k);t++){memcpy(state[t],base,256);for(int i=0;i<k;i++)if(t>>i&1)for(int w=0;w<32;w++)state[t][w]^=dirs[i][w];} for(int t=0;t<(1<<k);t++){uint64_t initial[32];memcpy(initial,state[t],256);for(int r=0;r<8;r++){round1(state[t],r);for(int w=0;w<32;w++)sums[r][w]^=state[t][w];}if(j==0){uint8_t h[32];krakken_hash_scalar(h,32,(uint8_t*)initial,159);if(memcmp(h,state[t],32))abort();}}if(fwrite(sums,1,sizeof sums,o)!=sizeof sums)abort();}}fclose(f);fclose(d);fclose(o);return 0;}

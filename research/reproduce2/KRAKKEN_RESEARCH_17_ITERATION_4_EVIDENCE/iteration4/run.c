#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"

void theta_scalar(uint64_t*);void tentacle_mds_scalar(uint64_t*);void rho_scalar(uint64_t*);void pi_scalar(uint64_t*);void chi_scalar(uint64_t*);void butterfly_diffusion_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
static unsigned char si[256], im[8][8];
static uint64_t rol(uint64_t a,unsigned k){return (a<<k)|(a>>(64-k));}
static uint64_t ror(uint64_t a,unsigned k){return rol(a,64-k);}
static unsigned gf(unsigned a,unsigned b){unsigned z=0;for(;b;b>>=1){if(b&1)z^=a;a=(a<<1)^((a&128)?0x11d:0);}return z;}
static void prep(void){for(int i=0;i<256;i++)si[ABYSSAL_SBOX[i]]=i;unsigned m[8][16]={0},co[]={1,1,4,1,8,5,2,9};for(int i=0;i<8;i++){for(int j=0;j<8;j++)m[i][j]=co[(j-i+8)&7];m[i][8+i]=1;}for(int j=0;j<8;j++){int p=j;while(p<8&&!m[p][j])p++;if(p==8)abort();for(int k=0;k<16;k++){unsigned t=m[p][k];m[p][k]=m[j][k];m[j][k]=t;}unsigned v=1;while(gf(m[j][j],v)!=1)v++;for(int k=0;k<16;k++)m[j][k]=gf(m[j][k],v);for(int i=0;i<8;i++)if(i!=j){v=m[i][j];for(int k=0;k<16;k++)m[i][k]^=gf(v,m[j][k]);}}for(int i=0;i<8;i++)for(int j=0;j<8;j++)im[i][j]=m[i][j+8];}
static uint64_t mul(uint64_t a,unsigned b){uint64_t z=0;for(;b;b>>=1){if(b&1)z^=a;a=((a<<1)&0xfefefefefefefefeULL)^(((a&0x8080808080808080ULL)>>7)*0x1dULL);}return z;}
static void invprefix(uint64_t*x){static const int rho[]={32,1,62,28,36,44,15,61,6,19,24,55,3,10,43,17,25,39,41,59,47,8,56,14,18,35,21,33,2,49,22,51};uint64_t z[32],v[32];for(int i=0;i<32;i++){int c=i/4,y=i%4;z[i]=ror(x[((c+3*y)&7)*4+y],rho[i]);}for(int y=0;y<4;y++)for(int c=0;c<8;c++){uint64_t w=0;for(int j=0;j<8;j++)w^=mul(z[j*4+y],im[c][j]);v[c*4+y]=w;}memcpy(x,v,256);theta_scalar(x);}

static void step(uint64_t*x,int r){theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);chi_scalar(x);butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);}
static void rd(FILE*f,void*x,size_t n){if(fread(x,1,n,f)!=n)abort();}static void wr(FILE*f,void*x,size_t n){if(fwrite(x,1,n,f)!=n)abort();}
static unsigned bit(uint64_t*x,int b){return (x[b/64]>>(b%64))&1;}
int main(int argc,char**argv){init_rc_vectors();prep();uint64_t d[32]={0},z[32];d[10]=0x6dULL<<40;d[14]=0x6dULL<<8;memcpy(z,d,256);invprefix(d);uint64_t t[32];memcpy(t,d,256);theta_scalar(t);tentacle_mds_scalar(t);rho_scalar(t);pi_scalar(t);if(memcmp(t,z,256))abort();
if(argc==2 && !strcmp(argv[1],"delta")){wr(stdout,d,256);return 0;}
if(argc==2 && !strcmp(argv[1],"train")){FILE*f=fopen("cube.bin","rb"),*o=fopen("train.bin","wb");if(!f||!o)abort();for(int i=0;i<16384;i++){uint64_t x[32];rd(f,x,256);for(int r=0;r<8;r++){step(x,r);wr(o,x,256);}}fclose(f);fclose(o);return 0;}
if(argc<2)abort();int n=atoi(argv[1]);FILE*f=fopen("valid_bases.bin","rb"),*o=fopen("valid.bin","wb"),*m=fopen("winners.txt","r");if(!f||!o||!m)abort();int winners[8];for(int r=0;r<8;r++)if(fscanf(m,"%d",&winners[r])!=1)abort();for(int i=0;i<n;i++){uint64_t x[32],y[32];rd(f,x,256);for(int j=0;j<32;j++)y[j]=x[j]^d[j];for(int r=0;r<8;r++){step(x,r);step(y,r);for(int j=0;j<32;j++)t[j]=x[j]^y[j];unsigned char a=bit(t,210)|((bit(t,11)^bit(t,1419)^bit(t,1630))<<1)|(bit(t,winners[r])<<2);wr(o,&a,1);}}fclose(f);fclose(o);fclose(m);return 0;}

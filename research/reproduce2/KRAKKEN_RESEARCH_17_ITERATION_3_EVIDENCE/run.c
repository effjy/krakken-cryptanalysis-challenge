#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"
#define N 4160
void theta_scalar(uint64_t*);void butterfly_diffusion_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
static unsigned char si[256], im[8][8];
static uint64_t rol(uint64_t a,unsigned k){return (a<<k)|(a>>(64-k));}
static uint64_t ror(uint64_t a,unsigned k){return rol(a,64-k);}
static unsigned gf(unsigned a,unsigned b){unsigned z=0;for(;b;b>>=1){if(b&1)z^=a;a=(a<<1)^((a&128)?0x11d:0);}return z;}
static void prep(void){for(int i=0;i<256;i++)si[ABYSSAL_SBOX[i]]=i;unsigned m[8][16]={0},co[]={1,1,4,1,8,5,2,9};for(int i=0;i<8;i++){for(int j=0;j<8;j++)m[i][j]=co[(j-i+8)&7];m[i][8+i]=1;}for(int j=0;j<8;j++){int p=j;while(p<8&&!m[p][j])p++;if(p==8)abort();for(int k=0;k<16;k++){unsigned t=m[p][k];m[p][k]=m[j][k];m[j][k]=t;}unsigned v=1;while(gf(m[j][j],v)!=1)v++;for(int k=0;k<16;k++)m[j][k]=gf(m[j][k],v);for(int i=0;i<8;i++)if(i!=j){v=m[i][j];for(int k=0;k<16;k++)m[i][k]^=gf(v,m[j][k]);}}for(int i=0;i<8;i++)for(int j=0;j<8;j++)im[i][j]=m[i][j+8];}
static uint64_t mul(uint64_t a,unsigned b){uint64_t z=0;for(;b;b>>=1){if(b&1)z^=a;a=((a<<1)&0xfefefefefefefefeULL)^(((a&0x8080808080808080ULL)>>7)*0x1dULL);}return z;}
static void invprefix(uint64_t*x){static const int rho[]={32,1,62,28,36,44,15,61,6,19,24,55,3,10,43,17,25,39,41,59,47,8,56,14,18,35,21,33,2,49,22,51};uint64_t z[32],v[32];for(int i=0;i<32;i++){int c=i/4,y=i%4;z[i]=ror(x[((c+3*y)&7)*4+y],rho[i]);}for(int y=0;y<4;y++)for(int c=0;c<8;c++){uint64_t w=0;for(int j=0;j<8;j++)w^=mul(z[j*4+y],im[c][j]);v[c*4+y]=w;}memcpy(x,v,256);theta_scalar(x);}
static uint64_t invs(uint64_t a){uint64_t y=0;for(int i=0;i<8;i++)y|=(uint64_t)si[(a>>(8*i))&255]<<(8*i);return y;}
static void invround(uint64_t*x,int r){uint64_t y[32];for(int i=0;i<32;i++)y[i]=ror(x[(i*7)&31],11)^rc_get(r)[i];memcpy(x,y,256);for(int c=0;c<8;c++){uint64_t a=x[4*c],b=ror(x[4*c+1],7),v=x[4*c+2],d=ror(x[4*c+3],19);v-=a^(a<<31);d-=b^(b<<31);a-=v^(v>>17);b-=d^(d>>17);x[4*c]=a;x[4*c+1]=b;x[4*c+2]=v;x[4*c+3]=d;}int rot[5]={13,23,37,41,53};for(int s=4;s>=0;s--)for(int i=0;i<32;i++)if(!(i&(1<<s))){int j=i^(1<<s);x[j]^=rol(x[i],rot[s]);x[i]^=x[j];}for(int y=0;y<4;y++)for(int p=0;p<4;p++){int a=8*p+y,b=a+4;uint64_t u=x[a],v=x[b];x[b]=invs(v)^rol(u,32);x[a]=invs(u)^rol(x[b],32);}invprefix(x);}
static void tail(uint64_t*x,int r){butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);}
static void rd(FILE*f,void*x,size_t n){if(fread(x,1,n,f)!=n)abort();}static void wr(FILE*f,void*x,size_t n){if(fwrite(x,1,n,f)!=n)abort();}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):N;init_rc_vectors();prep();FILE*f=fopen("bases.bin","rb"),*o=fopen("actual.bin","wb"),*t=fopen("targets.bin","wb");if(!f||!o||!t)abort();static uint64_t bases[N][2][32];rd(f,bases,sizeof bases);fclose(f);for(int r=1;r<=8;r++){for(int i=0;i<n;i++){uint64_t y[4][32],x[4][32],z[32],d[32],e[32];memcpy(y[0],bases[i][0],256);memcpy(y[1],bases[i][1],256);memcpy(y[2],y[0],256);memcpy(y[3],y[1],256);int words[]={9,13,26,30};for(int j=0;j<4;j++){int w=words[j];y[2][w]=y[1][w];y[3][w]=y[0][w];}for(int j=0;j<4;j++){tail(y[j],r-1);memcpy(x[j],y[j],256);for(int s=r-1;s>=0;s--)invround(x[j],s);memcpy(z,x[j],256);krakken_permute_scalar_rounds(z,r);if(memcmp(z,y[j],256))abort();}for(int w=0;w<32;w++){z[w]=x[0][w]^x[1][w]^x[2][w];d[w]=z[w]^x[3][w];}krakken_permute_scalar_rounds(z,r);for(int w=0;w<32;w++)e[w]=z[w]^y[3][w];wr(t,y,sizeof y);wr(o,d,256);wr(o,e,256);}fprintf(stderr,"depth %d complete, %d inverse target checks passed\n",r,4*n);}fclose(t);fclose(o);return 0;}

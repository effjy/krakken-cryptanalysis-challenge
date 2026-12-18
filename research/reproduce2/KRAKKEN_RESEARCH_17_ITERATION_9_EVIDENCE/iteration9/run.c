#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "krakken.h"
void theta_scalar(uint64_t*);void tentacle_mds_scalar(uint64_t*);void rho_scalar(uint64_t*);void pi_scalar(uint64_t*);void chi_scalar(uint64_t*);void pressure_arx_scalar(uint64_t*);void beta_iota_scalar(uint64_t*,int);void ink_cloud_shuffle(uint64_t*);
#define N 2304
static void roundi(uint64_t*x,int i){theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);chi_scalar(x);butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,i&7);ink_cloud_shuffle(x);}
static void rd(FILE*f,void*p,size_t n){if(fread(p,1,n,f)!=n)abort();}
static void wr(FILE*f,void*p,size_t n){if(fwrite(p,1,n,f)!=n)abort();}
static FILE* op(char*n,char*m){FILE*f=fopen(n,m);if(!f)abort();return f;}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):N;init_rc_vectors();FILE*f=op("bases.bin","rb"),*rf=op("ideal_pairs.bin","rb"),*o=op("actual.bin","wb"),*q=op("ideal.bin","wb"),*inp=op("inputs.bin","wb");for(int s=0;s<8;s++){for(int t=0;t<n;t++){uint64_t x[32],y[32],a[32],b[32],c[32],d[32],e[32],u[32],v[32],g[32],h[32];uint64_t out[8][32],ref[8][32];if(fseek(f,((long)s*N+t)*256,SEEK_SET))abort();rd(f,x,256);memcpy(y,x,256);roundi(y,s);wr(inp,x,256);wr(inp,y,256);memcpy(a,x,256);memcpy(b,y,256);memcpy(g,x,256);memcpy(h,y,256);for(int r=0;r<8;r++){roundi(a,r);roundi(b,r);memcpy(c,a,256);roundi(c,s);for(int j=0;j<32;j++)out[r][j]=c[j]^b[j];if(fseek(rf,(((long)s*N+t)*8+r)*512,SEEK_SET))abort();rd(rf,u,256);rd(rf,v,256);roundi(u,s);for(int j=0;j<32;j++)ref[r][j]=u[j]^v[j];if(t<32){roundi(g,s+r);roundi(h,s+r+1);memcpy(d,g,256);roundi(d,s+r+1);if(memcmp(d,h,256))abort();}if(t<4){memcpy(e,x,256);krakken_permute_scalar_rounds(e,r+1);if(memcmp(e,a,256))abort();memcpy(e,y,256);krakken_permute_scalar_rounds(e,r+1);if(memcmp(e,b,256))abort();}}wr(o,out,sizeof out);wr(q,ref,sizeof ref);}fprintf(stderr,"phase %d complete, %d pairs\n",s,n);}fclose(f);fclose(rf);fclose(o);fclose(q);fclose(inp);return 0;}

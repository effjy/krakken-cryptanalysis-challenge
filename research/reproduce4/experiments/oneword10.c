#include "../krakken.h"
#include <stdio.h>
#include <assert.h>
#include <string.h>
void theta_scalar(uint64_t *);
void tentacle_mds_scalar(uint64_t *);
void pi_scalar(uint64_t *);
void rho_scalar(uint64_t *);
typedef uint64_t W;
typedef __uint128_t M;
static M masks[8][510];
static unsigned char cost[256][256];
static int count(M z){return __builtin_popcountll(z)+__builtin_popcountll(z>>64);}
static M post(W *s,int *ops){
 tentacle_mds_scalar(s);rho_scalar(s);pi_scalar(s);
 unsigned char *a=(unsigned char*)s;
 M r=0;*ops=0;
 for(int i=0;i<256;i++)if(!(i&32)){
   unsigned p=a[i],q=a[i^36];
   *ops+=cost[p][q];
   r=(r<<1)|(!!(p|q));
 }
 return r;
}
int main(void){
 for(int p=0;p<256;p++)for(int q=0;q<256;q++){
  cost[p][q]=(p!=q)+!!(p|q);
  if(p!=q)for(int t=0;t<256;t++)if((ABYSSAL_SBOX[t]^ABYSSAL_SBOX[t^p^q])==q)cost[p][q]=1;
 }
 for(int j=0;j<8;j++)for(int t=0;t<510;t++){
  W x=t%255+1,w[32]={x<<(8*j)};
  for(int i=0;i<4;i++){
   w[28+i]=x<<(8*j);
   w[4+i]=((x>>1)|((W)(t/255)<<7))<<(8*j);
  }
  int k;masks[j][t]=post(w,&k);
 }
 for(int i=1;i<7;i++)for(int j=i+1;j<8;j++){
  int best=128;
  for(int a=0;a<510;a++)for(int b=0;b<510;b++){
   M u=masks[0][a]|masks[i][b];
   if(count(u)>=best)continue;
   for(int c=0;c<510;c++){
    int v=count(u|masks[j][c]);if(v<best)best=v;
   }
  }
  printf("triple %d %d %d\n",i,j,best);
 }
 for(int i=0;i<=4;i++){
  int best=256;
  for(W x=1;x<256;x++)for(W y=i?1:0;y<(i?256:1);y++){
   W z=x|(y<<(8*i)),s[32]={z};int k;
   theta_scalar(s);M u=post(s,&k);
   if(k<best)best=k;
   if(k<67)printf("candidate %lx %d %d\n",z,count(u),k);
  }
  printf("local %d %d\n",i,best);
 }
}

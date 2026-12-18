#include <stdint.h>
#include <stdio.h>
void tentacle_mds_scalar(uint64_t*);
void rho_scalar(uint64_t*);
void pi_scalar(uint64_t*);
static int cost(int y,int a,int b,int c,int d){
 uint64_t w[32]={0};w[y]=a;w[4+y]=b;w[8+y]=c;w[28+y]=d;
 tentacle_mds_scalar(w);rho_scalar(w);pi_scalar(w);
 int s=0;
 for(int i=y;i<32;i+=8){
  uint64_t q=w[i+4],p=w[i]|(q>>32)|(q<<32);
  for(;p;p>>=8)s+=!!(p&255);
 }
 return s;
}
int main(void){
 for(int h=0;h<2;h++)for(int odd=0;odd<2;odd++){
  int best=200;
  for(int p=odd;p<256;p+=2){
   int f[4][256],dp[2][256],arg[2][256];
   for(int y=0;y<4;y++)for(int x=0;x<256;x++)
    f[y][x]=cost(y,x^6,(y?0:6)^(p/2+128*h),3,p);
   for(int i=0;i<2;i++)for(int r=0;r<256;r++){
    dp[i][r]=100;
    for(int x=0;x<256;x++){
     int v=f[2*i][x]+f[2*i+1][x^r];
     if(v<dp[i][r])dp[i][r]=v,arg[i][r]=x;
    }
   }
   for(int r=0;r<256;r++)if(dp[0][r]+dp[1][r^p]<best){
    best=dp[0][r]+dp[1][r^p];int a=arg[0][r],b=arg[1][r^p];
    printf("%d %d %d %d %d %d %d %d\n",h,odd,best,p,a,a^r,b,b^p^r);
   }
  }
 }
}

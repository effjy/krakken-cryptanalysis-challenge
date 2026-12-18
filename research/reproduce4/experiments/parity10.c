#include <stdint.h>
#include <stdio.h>
void tentacle_mds_scalar(uint64_t *);
void rho_scalar(uint64_t *);
void pi_scalar(uint64_t *);
static int cost(int y,int x,int p,int h){
 uint64_t a[32]={0};a[y]=x;a[y+4]=(p>>1)|(128*h);a[y+28]=p;
 tentacle_mds_scalar(a);rho_scalar(a);pi_scalar(a);
 int n=0;
 for(int i=y;i<32;i+=8){
  uint64_t b=a[i+4],c=a[i]|(b>>32)|(b<<32);
  for(;c;c>>=8)n+=!!(c&255);
 }
 return n;
}
int main(void){
 for(int h=0;h<2;h++){
  int best=129;
  for(int p=1;p<256;p++){
   int v[4][256],q[2][256];
   for(int i=0;i<4;i++)for(int x=0;x<256;x++)v[i][x]=cost(i,x,p,h);
   for(int k=0;k<2;k++)for(int r=0;r<256;r++){
    q[k][r]=129;
    for(int x=0;x<256;x++){
     int z=v[2*k][x]+v[2*k+1][r^x];if(z<q[k][r])q[k][r]=z;
    }
   }
   for(int r=0;r<256;r++)if(q[0][r]+q[1][r^p]<best)best=q[0][r]+q[1][r^p];
  }
  printf("incoming %d lower %d\n",h,best);
 }
}

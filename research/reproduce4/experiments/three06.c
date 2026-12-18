#include <stdint.h>
#include <stdio.h>
#include <string.h>
void tentacle_mds_scalar(uint64_t*);
void rho_scalar(uint64_t*);
void pi_scalar(uint64_t*);
static uint64_t val[4][3][256][8];
static int cost(int y,int a,int b,int c){
 int s=0;
 for(int i=0;i<8;i+=2){
  uint64_t p=val[y][0][a][i]^val[y][1][b][i]^val[y][2][c][i];
  uint64_t q=val[y][0][a][i+1]^val[y][1][b][i+1]^val[y][2][c][i+1];
  p|=(q<<32)|(q>>32);
  for(;p;p>>=8)s+=!!(p&255);
 }
 return s;
}
int main(void){
 for(int y=0;y<4;y++)for(int i=0;i<3;i++)for(int j=0;j<256;j++){
  uint64_t a[32]={0};a[4*i+y]=j;
  tentacle_mds_scalar(a);rho_scalar(a);pi_scalar(a);
  for(int k=0;k<8;k++)val[y][i][j][k]=a[4*k+y];
 }
 int best[4][4][3];memset(best,0x3f,sizeof best);
 for(int a=0;a<256;a++)for(int c=0;c<256;c++){
  int low[4]={99,99,99,99},arg[4]={0};
  for(int y=0;y<4;y++)for(int b=0;b<256;b++){
   if(!(a|b|c))continue;
   int z=cost(y,a,b,c);
   if(z<low[y])low[y]=z,arg[y]=b;
  }
  for(int y=0;y<4;y++)for(int j=y+1;j<4;j++){
    int t=c?1:0,z=low[y]+low[j];
    if(z<best[y][j][t]){best[y][j][t]=z;printf("%d %d %d %d %d %d %d %d\n",y,j,t,z,a,arg[y],arg[j],c);}
    if(c)for(int b=0;b<256;b++)for(int h=0;h<2;h++){
     int r=b^((c*2+h)&255);
     z=cost(y,a,b,c)+cost(j,a,r,c);
     if(z<best[y][j][2]){best[y][j][2]=z;printf("%d %d 2 %d %d %d %d %d\n",y,j,z,a,b,r,c);}
    }
  }
 }
}

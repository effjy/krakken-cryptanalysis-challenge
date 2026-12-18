#include <stdint.h>
#include <string.h>
#include <assert.h>
typedef uint64_t W;
typedef unsigned char B;
static B inv[256],tab[8][8][256];
static B prod(int a,int b){
 int z=0;
 while(b){
  if(b&1)z^=a;
  a=(a<<1)^((a&128)?285:0);b>>=1;
 }
 return z;
}
static B reciprocal(B a){
 for(int b=1;b<256;b++)if(prod(a,b)==1)return b;
 return 0;
}
static B r8(int x,int k){return (B)((x<<k)|(x>>(8-k)));}
static W right(W x,int k){return k?(x>>k)|(x<<(64-k)):x;}
void prepare10(void){
 for(int x=0;x<256;x++){
  B a=x^165;
  inv[x]=reciprocal(r8(a^r8(a,1)^r8(a,4),6));
 }
 B mat[8][16]={0},m[]={1,1,4,1,8,5,2,9};
 for(int i=0;i<8;i++){
  for(int j=0;j<8;j++)mat[i][j]=m[(j+8-i)%8];
  mat[i][8+i]=1;
 }
 for(int i=0;i<8;i++){
  // All leading square minors are nonsingular.
  B f=reciprocal(mat[i][i]);assert(f);
  for(int k=0;k<16;k++)mat[i][k]=prod(mat[i][k],f);
  for(int j=0;j<8;j++)if(j!=i){
   f=mat[j][i];
   for(int k=0;k<16;k++)mat[j][k]^=prod(f,mat[i][k]);
  }
 }
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(int x=0;x<256;x++)
  tab[i][j][x]=prod(x,mat[i][j+8]);
}
void back10(W *s,const W *rc){
 int rho[]={32,1,62,28,36,44,15,61,6,19,24,55,3,10,43,17,25,39,41,59,47,8,56,14,18,35,21,33,2,49,22,51};
 int turns[]={13,23,37,41,53};
 for(int round=7;round>=0;round--){
  W a[32],z[32],p[8]={0};
  for(int j=0;j<32;j++)a[j]=right(s[7*j%32],11)^rc[round*32+j];
  for(int j=0;j<32;j++)if(!(j&2)){
   W u=right(a[j],7*(j&1)),v=right(a[j+2],19*(j&1));
   W b=v-(u^(u<<31));
   a[j]=u-(b^(b>>17));a[j+2]=b;
  }
  for(int k=4;k>=0;k--)for(int j=0;j<32;j++)if(j&(1<<k)){
   int i=j^(1<<k);
   a[j]^=right(a[i],64-turns[k]);a[i]^=a[j];
  }
  B *t=(B*)a;
  for(int k=0;k<256;k++)if(k&32){
   B b=inv[t[k]]^t[k^36];
   t[k^36]=inv[t[k^36]]^b;t[k]=b;
  }
  for(int j=0;j<32;j++)z[j]=right(a[(j+12*(j%4))%32],rho[j]);
  memset(s,0,256);
  for(int i=0;i<8;i++)for(int k=0;k<32;k++)for(int j=0;j<8;j++)
   ((B*)s)[32*i+k]^=tab[i][j][((B*)z)[32*j+k]];
  for(int j=0;j<32;j++)p[j/4]^=s[j];
  for(int j=0;j<32;j++)s[j]^=right(p[(j/4+7)%8],1)^p[(j/4+1)%8];
 }
}

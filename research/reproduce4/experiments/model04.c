#include "../krakken.h"
#include <string.h>
typedef uint64_t W;
static W rot(W v,int r){return v>> (64-r) | v<<r;}
static unsigned product(unsigned a,unsigned b){
 unsigned z=0;
 for(int i=0;i<8;i++)if((b>>i)&1)z^=a<<i;
 for(int i=14;i>=8;i--)if((z>>i)&1)z^=285<<(i-8);
 return z;
}
static unsigned char table[8][256];
void setup(void){
 int m[]={1,1,4,1,8,5,2,9};
 for(int i=0;i<8;i++)for(int j=0;j<256;j++)table[i][j]=product(m[i],j);
}
void linear(W *s){
 int r[]={32,1,62,28,36,44,15,61,6,19,24,55,3,10,43,17,25,39,41,59,47,8,56,14,18,35,21,33,2,49,22,51};
 W q[32]={0};
 for(int i=0;i<32;i++){
  W w=s[i];
  for(int j=0;j<4;j++)w^=s[((i&28)+4+j)%32]^rot(s[((i&28)+28+j)%32],63);
  for(int k=0;k<8;k++)for(int b=0;b<8;b++)
   q[(i+32-4*k)%32]^=(W)table[k][(w>>(8*b))&255]<<(8*b);
 }
 for(int i=0;i<32;i++)s[(i+12*(i%4))%32]=rot(q[i],r[i]);
}
void sub(W *s){
 unsigned char *a=(unsigned char*)s;
 for(int i=0;i<256;i++)if(!(i&32)){
  int j=i^36;
  a[i]=ABYSSAL_SBOX[a[i]^a[j]];
  a[j]=ABYSSAL_SBOX[a[j]^a[i]];
 }
}
void fly(W *s){
 int r[]={13,23,37,41,53};
 for(int k=0;k<5;k++)for(int j=0;j<32;j++)if(j&(1<<k)){
  int i=j-(1<<k);
  W p=s[i]^s[j];
  s[j]^=rot(p,r[k]);s[i]=p;
 }
}
void finish(W *s,const W *rc){
 W out[32];
 for(int i=0;i<32;i++)if(!(i&2)){
  W b=s[i+2],p=s[i]+(b^(b>>17)),q=b+(p^(p<<31));
  out[i]=i%2?rot(p,7):p;out[i+2]=i%2?rot(q,19):q;
 }
 for(int i=0;i<32;i++)s[i*7%32]=rot(out[i]^rc[i],11);
}
void trace04(W *s,W *rc,int rounds,W *log){
 for(int i=0;i<rounds;i++){
  linear(s);
  if(i==1)memcpy(log+32,s,256);
  sub(s);
  if(i==1)memcpy(log+64,s,256);
  fly(s);finish(s,rc+32*i);
  if(i==0||i==1||i==7)memcpy(log+(i==0?0:i==1?96:128),s,256);
 }
}

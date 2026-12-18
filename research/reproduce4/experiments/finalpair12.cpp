#define main oldmain
#include "two11.cpp"
#undef main
W tab12[4][3][256][8];
Info triple(int y,int a,int b,int c){
 W s[8];
 for(int i=0;i<8;i++)s[i]=tab12[y][0][a][i]^tab12[y][1][b][i]^tab12[y][2][c][i];
 int n=0;W m=0;
 for(int j=0;j<8;j+=2){
  W u=s[j],v=s[j+1];v=(v>>32)|(v<<32);
  for(int t=0;t<8;t++){
   int x=(u&255)|((v&255)<<8);n+=costs[x];m=m*2+!!x;
   u>>=8;v>>=8;
  }
 }
 return {m,n};
}
int main(){
 for(int p=0;p<256;p++)for(int q=0;q<256;q++){
  int &c=costs[p|(q<<8)];c=!!(p|q)+(p!=q);
  if(p!=q)for(int t=0;t<256;t++)if((ABYSSAL_SBOX[t]^ABYSSAL_SBOX[t^p^q])==q)c=1;
 }
 for(int y=0;y<4;y++)for(int i=0;i<3;i++)for(int j=0;j<256;j++){
  W a[32]={};a[4*i+y]=j;
  tentacle_mds_scalar(a);rho_scalar(a);pi_scalar(a);
  for(int k=0;k<8;k++)tab12[y][i][j][k]=a[4*k+y];
 }
 struct Item{W mask;int a,b,c,r,h;};vector<Item> values[4][4];vector<W> V[4][4],rare[4][4];int best[4][4]={};long long cnt[4][4][22]={};
 for(int a=0;a<256;a++)for(int c=0;c<256;c++){
  Info z[4][256];
  for(int y=0;y<4;y++)for(int b=0;b<256;b++)z[y][b]=triple(y,a,b,c);
  for(int y=0;y<4;y++)for(int j=y+1;j<4;j++)for(int b=0;b<256;b++)for(int h=0;h<=(j==3);h++){
    int r=j==3?(b^((2*c+h)&255)):b;
    int n=z[y][b].ops+z[j][r].ops,m=wt(z[y][b].slots)+wt(z[j][r].slots);
    if(!m)continue;
    if(m<=16){
     W mask=z[y][b].slots|(z[j][r].slots<<32);
     values[y][j].push_back({mask,a,b,c,r,h});
     if(!(a|c)&&h)rare[y][j].push_back(mask);
     else V[y][j].push_back(mask);
    }
    if(!(a|c)&&h)continue;
    if(m<22)cnt[y][j][m]++;
    if(!best[y][j]||n<best[y][j]){best[y][j]=n;printf("min %d %d %d %d %d %d %d %d\n",y,j,n,m,a,b,r,c);}
  }
 }
 for(int y=0;y<4;y++)for(int j=y+1;j<4;j++){
 if(j!=1 && !(y==1 && j==3))continue;
 auto &v=values[y][j];
 int num=0,bestscore=999;
 for(auto t:v)for(auto u:v){
  if(j==3&&(t.h!=0||u.h!=(t.c>>7)||(u.c>>7)))continue;
  if(wt(t.mask|shift(u.mask,7))>16)continue;
  num++;
  W s[32]={};
  s[y]=s[j]=t.a+256*u.a;s[y+4]=t.b+256*u.b;s[j+4]=t.r+256*u.r;s[y+8]=s[j+8]=t.c+256*u.c;
  tentacle_mds_scalar(s);rho_scalar(s);pi_scalar(s);
  int cost=0;unsigned char *b=(unsigned char*)s;
  for(int k=0;k<256;k++)if(!(k&32))cost+=costs[b[k]+256*b[k^36]];
  bestscore=min(bestscore,cost);
 }
 printf("%d %d %zu %d %d\n",y,j,v.size(),num,bestscore);}
}

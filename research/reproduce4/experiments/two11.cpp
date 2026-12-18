#include <vector>
#include <map>
#include <cstdio>
#include <algorithm>
extern "C" {
#include "../krakken.h"
void tentacle_mds_scalar(uint64_t*);
void rho_scalar(uint64_t*);
void pi_scalar(uint64_t*);
}
using namespace std;
using W=uint64_t;
static int costs[65536];
static int wt(W x){return __builtin_popcountll(x);}
struct Info {W slots;int ops;};
Info cell(int y,W a,W b){
 W s[32]={};s[y]=a;s[y+4]=b;
 tentacle_mds_scalar(s);rho_scalar(s);pi_scalar(s);
 int n=0;W m=0;
 for(int j=0;j<8;j+=2){
  W u=s[4*j+y],v=s[4*j+4+y];v=(v>>32)|(v<<32);
  for(int t=0;t<8;t++){
   int x=(u&255)|((v&255)<<8);n+=costs[x];m=m*2+!!x;
   u>>=8;v>>=8;
  }
 }
 return {m,n};
}
W shift(W x,int k){
 const W ones=0x0101010101010101ULL;
 W low=((1<<k)-1)*ones;
 return ((x<<k)&~low)|((x>>(8-k))&low);
}
static Info A[4][65536];
int main(){
 for(int p=0;p<256;p++)for(int q=0;q<256;q++){
  int &c=costs[p|(q<<8)];c=!!(p|q)+(p!=q);
  if(p!=q)for(int t=0;t<256;t++)if((ABYSSAL_SBOX[t]^ABYSSAL_SBOX[t^p^q])==q)c=1;
 }
 for(int y=0;y<4;y++)for(int v=1;v<65536;v++)A[y][v]=cell(y,v&255,v>>8);
 for(int y=0;y<4;y++)for(int z=-1;z<y;z++){
  map<W,vector<int>> S;int best=100,idx=0;
  for(int v=1;v<65536;v++){
   W x=A[y][v].slots;int n=A[y][v].ops;
   if(z>=0){x|=A[z][v].slots<<32;n+=A[z][v].ops;}
   S[x].push_back(v);
   if(n<best)best=n,idx=v;
  }
  printf("%d %d single %d arg %x size %zu",y,z,best,idx,S.size());
  for(int j=1;j<=4;j++){
   int minpair=100;long long cnt=0;
   int low=999;for(auto &p:S)for(auto &q:S){
    int r=wt(p.first|shift(q.first,j));minpair=min(minpair,r);
    if(z>=0 && r<22){
     for(int u:p.second)for(int v:q.second){
      W a=(u&255)|((W)(v&255)<<(8*(8-j))),b=(u>>8)|((W)(v>>8)<<(8*(8-j)));
      low=min(low,cell(y,a,b).ops+cell(z,a,b).ops);cnt++;
     }
    }
   }
   printf(" (%d %lld %d)",minpair,cnt,low);
  }
  puts("");fflush(stdout);
 }
}

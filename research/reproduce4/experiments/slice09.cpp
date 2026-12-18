#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;
using W=uint64_t;
extern "C" void tentacle_mds_scalar(W*),rho_scalar(W*),pi_scalar(W*);
using U=__uint128_t;
int s,r,y,n,cap,fixkey=-1;
U col[50],masks[16];
W bit(int i){return W(1)<<i;}
U transform(W x){
 W w[32]={};
 for(int i=0;i<8;i++) w[4*i+y]=(x>>(8*i))&255;
 tentacle_mds_scalar(w);rho_scalar(w);pi_scalar(w);
 U z=0;
 for(int i=0;i<8;i++){
  W v=w[4*((i+3*y)%8)+y];
  // recover byte of M output by undoing rho
  static const int rho[]={32,1,62,28,36,44,15,61,6,19,24,55,3,10,43,17,25,39,41,59,47,8,56,14,18,35,21,33,2,49,22,51};
  int k=rho[4*i+y];
  z|=U((v>>k|v<<(64-k))&255)<<(8*i);
 }
 return z;
}
int cnt(W v){int c=0;for(int i=0;i<n;i++)c+=bool(v&masks[i]);return c;}
int hist[40];
struct Entry{W x;int cost;};
vector<Entry> table[4][65536];
void record(W x,int c){
 if(fixkey>=0)x|=W(fixkey^(y?0:6))<<(8*(s-1));
 unsigned key=((x>>((s-1)*8))&65535)^(y?0:6);
 table[y][key].push_back({x&(bit((s-1)*8)-1),c});
 hist[c]++;
}
void enumerate(int a,int left,W m){
 if(left){
  for(int j=a;j<=n-left;j++)enumerate(j+1,left-1,m|masks[j]);
  return;
 }
 W piv[64]={},labels[64],basis[50],out[50];int d=0;
 int l=8*(fixkey<0?s+1:s-1);
 for(int j=0;j<=l;j++){
  W x=bit(j),z=col[j],t=z&~m;
  while(t){
   int k=__builtin_ctzll(t);
   if(!piv[k]){piv[k]=z;labels[k]=x;break;}
   x^=labels[k];z^=piv[k];t=z&~m;
  }
  if(t)continue;
  if(j!=l){basis[d]=x;out[d++]=z;continue;}
  x^=bit(l);
  for(W i=0;i<bit(d);i++){
   if(i){int k=__builtin_ctzll(i);x^=basis[k];z^=out[k];}
   int c=0;bool canonical=true;
   for(int k=0;k<n && c<cap;k++)if(z&masks[k])c++;
   if(c<cap){
    int extra=cap-c;
    for(int k=0;k<n&&extra;k++)if(!(z&masks[k])){
     if(!(m&masks[k])){canonical=false;break;}extra--;
    }
   }
   if(canonical)record(x,c);
  }
 }
}
void generate(){
 static const int rho[]={32,1,62,28,36,44,15,61,6,19,24,55,3,10,43,17,25,39,41,59,47,8,56,14,18,35,21,33,2,49,22,51};
 W slots[32]={};
 for(int i=0;i<64;i++){
  int j=i/8,k=(j+3*y)%8;
  slots[(k/2)*8+((((i%8+rho[4*j+y])%64)/8)^((k%2)*4))]|=bit(i);
 }
 n=0;for(W z:slots)if(z)masks[n++]=z;
 for(int j=0;j<8*s;j++)col[j]=transform(bit(j));
 for(int j=0;j<8;j++)col[8*s+j]=transform(bit(56+j));
 col[8*(s+1)]=transform(W(r)<<(8*s));
 if(fixkey>=0){
 W g=(W(r)<<(8*s))|(W(fixkey>>8)<<56)|(W((fixkey&255)^(y?0:6))<<(8*(s-1)));
 col[8*(s-1)]=transform(g);
 }
 fill(hist,hist+40,0);
 enumerate(0,cap,0);
 if(fixkey>=0)return;printf("row %d",y);for(int j=0;j<=cap;j++)printf(" %d",hist[j]);puts("");fflush(stdout);
}
#include "join09.inc"
int main(int argc,char**argv){
 s=atoi(argv[1]);r=atoi(argv[2]);
 for(y=0;y<4;y++){limits[y]=cap=atoi(argv[3+y]);generate();} run();
}

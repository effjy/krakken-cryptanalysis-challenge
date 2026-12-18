#include <array>
#include <cstdint>
#include <cstdio>
#include <cassert>
#include <vector>
#include <cstring>
using Row=std::array<uint64_t,33>;
int rank(std::vector<Row> a,int bits){int k=0;for(int c=0;c<bits;c++){int j=k;while(j<(int)a.size()&&!((a[j][c/64]>>(c%64))&1))j++;if(j==(int)a.size())continue;std::swap(a[k],a[j]);for(j=k+1;j<(int)a.size();j++)if((a[j][c/64]>>(c%64))&1)for(int w=c/64;w<(bits+63)/64;w++)a[j][w]^=a[k][w];k++;}return k;}
int main(){for(auto name:{"actual.bin","ideal.bin"}){FILE*f=fopen(name,"rb");assert(f);for(int r=1;r<=8;r++){std::vector<Row>a[4];for(int i=0;i<2304;i++){uint64_t x[3][32],y[3][32];assert(fread(x,sizeof x,1,f)==1&&fread(y,sizeof y,1,f)==1);for(int j=0;j<3;j++){Row z{};for(int w=0;w<32;w++)z[w]=x[j][w]^y[j][w];z[32]=1;a[j].push_back(z);}Row z{};for(int j=0;j<2;j++)for(int w=0;w<12;w++)z[12*j+w]=x[j][20+w]^y[j][20+w];z[24]=1;a[3].push_back(z);}printf("%s %d %d %d %d %d\n",name,r,rank(a[0],2049),rank(a[1],2049),rank(a[2],2049),rank(a[3],1537));}assert(fgetc(f)==EOF);fclose(f);}}

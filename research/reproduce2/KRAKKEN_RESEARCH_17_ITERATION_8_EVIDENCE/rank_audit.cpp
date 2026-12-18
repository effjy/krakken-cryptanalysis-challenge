#include <array>
#include <vector>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
using Row=std::array<uint64_t,11>;
static std::vector<Row> table(65536);
static std::vector<unsigned> masks;
static unsigned rank(const std::vector<uint16_t>& z){std::array<Row,697> b{};bool used[697]={};unsigned k=0;for(auto x:z){Row v=table[x];for(int w=10;w>=0;--w){while(v[w]){int p=64*w+63-__builtin_clzll(v[w]);if(!used[p]){b[p]=v;used[p]=1;k++;goto done;}for(int t=0;t<=w;t++)v[t]^=b[p][t];}}done:if(k==697)break;}return k;}
int main(){for(int d=0;d<=3;d++)for(unsigned m=0;m<65536;m++)if(__builtin_popcount(m)==d)masks.push_back(m);if(masks.size()!=697)abort();for(unsigned x=0;x<65536;x++)for(unsigned k=0;k<697;k++)if((x&masks[k])==masks[k])table[x][k/64]|=1ULL<<(k%64);std::vector<uint16_t> graph;for(int a=0;a<16;a++)for(int c=0;c<16;c++)for(int A=0;A<16;A++)graph.push_back(a+16*c+256*A+4096*((c+A)&15));printf("graph %u\n",rank(graph));FILE*f=fopen("profiles.bin","rb"),*g=fopen("ideal_y.bin","rb");if(!f||!g)abort();std::vector<uint8_t> p(4096*144),q(4096*128);if(fread(p.data(),1,p.size(),f)!=p.size()||fread(q.data(),1,q.size(),g)!=q.size())abort();for(int panel=0;panel<2;panel++)for(int r=0;r<8;r++)for(int j=0;j<16;j++){std::vector<uint16_t> z;for(int i=0;i<4096;i++)z.push_back(p[144*i+j]+256*(panel?q[128*i+16*r+j]:p[144*i+16*(r+1)+j]));printf("%d %d %d %u\n",panel,r+1,j,rank(z));}return 0;}

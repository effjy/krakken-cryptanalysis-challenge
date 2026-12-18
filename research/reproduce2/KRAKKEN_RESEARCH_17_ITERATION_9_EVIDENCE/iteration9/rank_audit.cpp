#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
using Row=std::array<uint64_t,33>;
int main(){for(auto file:{"actual.bin","ideal.bin"}){std::ifstream f(file,std::ios::binary);if(!f)throw std::runtime_error(file);for(int s=0;s<8;s++){std::vector<std::array<Row,8>> data(2304);for(auto &rec:data)for(auto &v:rec){f.read((char*)v.data(),256);if(!f)throw std::runtime_error("short");v[32]=1;}for(int r=0;r<8;r++){std::vector<Row> piv(2049);int rank=0;for(auto &rec:data){Row v=rec[r];for(int w=0;w<33;w++){while(v[w]){int k=64*w+__builtin_ctzll(v[w]);if(k>2048)throw std::runtime_error("bad bit");if(piv[k][w]){for(int j=w;j<33;j++)v[j]^=piv[k][j];}else{piv[k]=v;rank++;goto next;}}}next:;if(rank==2049)break;}std::cout<<file<<","<<s<<","<<r+1<<","<<rank<<"\n";}}}}

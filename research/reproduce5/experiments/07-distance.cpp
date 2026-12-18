#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <vector>
int main(){
 for(int n:{4200,3400})for(int g=0;g<4;g++){
  std::vector<__uint128_t> h(n),v;
  assert(fread(h.data(),16,n,stdin)==(size_t)n);
  v.reserve(1+n+(size_t)n*(n-1)/2);
  v.push_back(0);
  for(int i=0;i<n;i++){
   v.push_back(h[i]);
   for(int j=0;j<i;j++)v.push_back(h[i]^h[j]);
  }
  std::sort(v.begin(),v.end());
  assert(std::adjacent_find(v.begin(),v.end())==v.end());
  printf("size %d group %d distinct syndromes %zu\n",n,g,v.size());
 }
 assert(getchar()==EOF);
}

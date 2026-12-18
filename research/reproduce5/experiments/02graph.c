#include "../krakken.c"
int main(void){
 for(int i=0;i<2112;i++){
   uint64_t x[32]={0};
   if(i>=2048)x[0]=i+10000; else x[i/64]=UINT64_C(1)<<(i%64);
   krakken_permute_scalar(x);
   if(fwrite(x,8,32,stdout)!=32)return 1;
 }
 return fflush(stdout)!=0;
}

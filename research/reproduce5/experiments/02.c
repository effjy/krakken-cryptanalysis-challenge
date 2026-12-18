#include "../krakken.c"
int main(void) {
 uint64_t x[32]={0};
 for(int i=0;i<2050;i++){
   krakken_permute_scalar(x);
   if(fwrite(x,8,32,stdout)!=32)return 1;
 }
 return fflush(stdout)!=0;
}

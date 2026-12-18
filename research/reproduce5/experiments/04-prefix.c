#include "../krakken.c"
int main(void){
 for(int i=0;i<2048;i++){
  uint64_t x[32]={0};
  x[i/64]=UINT64_C(1)<<(i%64);
  theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);
  if(fwrite(x,8,32,stdout)!=32)return 1;
 }
 return fflush(stdout)!=0;
}

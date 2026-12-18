#include "../krakken.c"
int main(void){
 uint64_t x[32];
 for(int j=0;j<4096;j++){
   memset(x,0,sizeof x);
   int b=j<2048?j:j-2048;
   x[b/64]=UINT64_C(1)<<(b%64);
   if(j<2048){
    theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);
   }else butterfly_diffusion_scalar(x);
   if(fwrite(x,8,32,stdout)!=32)return 1;
 }
 return fflush(stdout)!=0;
}

#include "../krakken.c"
int main(void){
 uint64_t x[32];
 for(int j=0;j<1280+2048;j++){
   memset(x,0,sizeof x);
   int b=j<1280?j:j-1280;
   x[b/64]=UINT64_C(1)<<(b%64);
   if(j<1280){
    theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);
   }else butterfly_diffusion_scalar(x);
   if(fwrite(x,8,32,stdout)!=32)return 1;
 }
 return fflush(stdout)!=0;
}

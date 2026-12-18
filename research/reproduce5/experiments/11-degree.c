#include "../krakken.c"
#include <stdio.h>
typedef uint64_t row[32];
static row a[1<<21];
static inline uint64_t sub11(uint64_t x){
 uint8_t *p=(uint8_t*)&x;
 for(int j=0;j<8;j++)p[j]=ABYSSAL_SBOX[p[j]];
 return x;
}
static void eval11(uint64_t *x){
 for(int r=0;r<8;r++){
  theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);
  for(int p=0;p<32;p+=8)for(int j=p;j<p+4;j++){
   x[j]=sub11(x[j]^rotl64(x[j+4],32));
   x[j+4]=sub11(x[j+4]^rotl64(x[j],32));
  }
  butterfly_diffusion_scalar(x);pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);
 }
}
int main(void){
 init_rc_vectors();
 #pragma omp parallel for schedule(static)
 for(int i=0;i<(1<<21);i++){
  for(int t=0;t<8;t++){
   row x={0};x[0]=i+(t<<21);x[19]=UINT64_C(0x86)<<56;
   eval11(x);
   if(i%4096==0){
    row z={0};z[0]=i+(t<<21);z[19]=UINT64_C(0x86)<<56;
    krakken_permute_scalar(z);assert(!memcmp(x,z,sizeof x));
   }
   for(int j=0;j<32;j++)a[i][j]^=x[j];
  }
 }
 for(int h=1;h<(1<<21);h*=2){
  #pragma omp parallel for
  for(int i=0;i<(1<<21);i++)if(i&h)
   for(int j=0;j<32;j++)a[i][j]^=a[i^h][j];
 }
 for(int i=0;i<(1<<21);i++)if(__builtin_popcount(i)==17)
  assert(fwrite(a[i],256,1,stdout)==1);
}

#include "../krakken.c"
int main(void){
 init_rc_vectors();
 uint64_t t=1;
 for(int r=0;r<8;r++)for(int n=0;n<32;n++){
  uint64_t x[32],z[32];
  for(int i=0;i<32;i++){
   t^=t<<13;t^=t>>7;t^=t<<17;x[i]=t;
  }
  theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);
  memcpy(z,x,sizeof z);
  chi_scalar(x);
  for(int i=0;i<16;i++)for(int j=0;j<8;j++){
   int a=8*(8*(i/4)+i%4)+j,b=8*(8*(i/4)+i%4+4)+(j^4);
   unsigned char *s=(unsigned char*)z,*o=(unsigned char*)x;
   assert(o[a]==ABYSSAL_SBOX[s[a]^s[b]]);
   assert(o[b]==ABYSSAL_SBOX[s[b]^o[a]]);
  }
  butterfly_diffusion_scalar(x);
  memcpy(z,x,sizeof z);
  pressure_arx_scalar(x);beta_iota_scalar(x,r);ink_cloud_shuffle(x);
  for(int i=0;i<32;i++){
   int j=i&~2,rot=(int[]){0,7,0,19}[i%4];
   uint64_t a=z[j],c=z[j+2],u=(a+(c^(c>>17)))&15,v=(c+u)&15;
   uint64_t obs=(x[7*i%32]>>(11+rot))^(rc_get(r)[i]>>rot);
   assert((obs&15)==((i&2)?v:u));
  }
 }
 puts("256 state-round controls, 32768 cells and 8192 aligned nibbles passed");
}

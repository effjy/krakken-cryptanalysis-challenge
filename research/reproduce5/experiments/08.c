#include "../krakken.c"
_Static_assert(KRAKKEN_ROUNDS==8 && sizeof(uint64_t)==8,"rounds and words");
static void step(uint64_t *x,const uint8_t *m){
 for(int j=0;j<160;j++)((unsigned char*)x)[j]^=m[j];
 for(int r=0;r<8;r++){
  theta_scalar(x);tentacle_mds_scalar(x);rho_scalar(x);pi_scalar(x);
  chi_scalar(x);butterfly_diffusion_scalar(x);pressure_arx_scalar(x);
  beta_iota_scalar(x,r);ink_cloud_shuffle(x);
 }
}
int main(int argc,char **argv){
 assert(argc==2);
 init_rc_vectors();
 uint8_t m[640],p[640],h[32];
 for(int j=0;j<640;j++)m[j]=(uint8_t)(j*37+5);
 for(int n=0;n<640;n++){
  uint64_t x[32]={0};
  memset(p,0,sizeof p);memcpy(p,m,n);
  p[n]=6;p[n/160*160+159]|=128;
  for(int j=0;j<=n/160;j++)step(x,p+160*j);
  krakken_hash_scalar(h,32,m,n);
  assert(!memcmp(x,h,32));
 }
 puts("640 length controls passed, lengths 0 through 639");
 FILE *f=fopen(argv[1],"wb");assert(f);
 int pos[]={0,19,39,59,79,99,119,158};
 for(int i=0;i<(1<<18);i++){
  memset(m,0,159);
  for(int j=0;j<8;j++)m[pos[j]]=i&(1<<j);
  m[70]=(i>>8)&255;m[71]=i>>16;
  krakken_hash_scalar(h,32,m,159);
  assert(fwrite(h,1,32,f)==32);
 }
 assert(!fclose(f));
}

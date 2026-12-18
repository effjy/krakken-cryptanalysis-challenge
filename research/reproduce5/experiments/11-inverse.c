#include "../krakken.c"
typedef uint64_t row[32];
static row table[1<<20];
static uint8_t inv[256];
static uint64_t lin[8][256];
static void setup(void){
 init_rc_vectors();
 for(int i=0;i<256;i++)inv[ABYSSAL_SBOX[i]]=i;
 uint64_t v[64]={0},u[64]={0};
 for(int i=0;i<64;i++){
  row x={0};x[4*(i/8)]=1ull<<(i%8);
  tentacle_mds_scalar(x);
  uint64_t z=0,t=1ull<<i;
  for(int j=0;j<8;j++)z|=x[4*j]<<(8*j);
  while(z){
   int j=__builtin_ctzll(z);
   if(!v[j]){v[j]=z;u[j]=t;break;}
   z^=v[j];t^=u[j];
  }
  assert(z);
 }
 for(int i=0;i<8;i++)for(int b=0;b<256;b++){
  uint64_t z=(uint64_t)b<<(8*i);
  while(z){int j=__builtin_ctzll(z);z^=v[j];lin[i][b]^=u[j];}
 }
}
static uint64_t undo(uint64_t x){
 uint8_t *b=(uint8_t*)&x;
 for(int j=0;j<8;j++)b[j]=inv[b[j]];
 return x;
}
static void reverse11(uint64_t *x){
 row z;
 for(int r=7;r>=0;r--){
  for(int j=0;j<32;j++)z[j]=rotr64(x[7*j%32],11)^rc[r][j];
  for(int i=0;i<32;i+=4){
   z[i+1]=rotr64(z[i+1],7);z[i+3]=rotr64(z[i+3],19);
   for(int j=i;j<i+2;j++){
    z[j+2]-=z[j]^(z[j]<<31);
    z[j]-=z[j+2]^(z[j+2]>>17);
   }
  }
  int rot[]={13,23,37,41,53};
  for(int s=4;s>=0;s--)for(int j=0;j<32;j++)if(!(j&(1<<s))){
   int k=j^(1<<s);z[k]^=rotl64(z[j],rot[s]);z[j]^=z[k];
  }
  for(int j=0;j<32;j++)if(!(j&4)){
   z[j+4]=undo(z[j+4])^rotl64(z[j],32);
   z[j]=undo(z[j])^rotl64(z[j+4],32);
  }
  for(int j=0;j<32;j++)x[j]=rotr64(z[(j+12*(j%4))%32],rho[j]);
  for(int y=0;y<4;y++)for(int b=0;b<8;b++){
   uint64_t w=0;
   for(int j=0;j<8;j++)w^=lin[j][(x[4*j+y]>>(8*b))&255];
   for(int j=0;j<8;j++)((uint8_t*)&x[4*j+y])[b]=w>>(8*j);
  }
  theta_scalar(x);
 }
}
int main(void){
 setup();
 #pragma omp parallel for
 for(int i=0;i<(1<<20);i++){
  table[i][0]=i;reverse11(table[i]);
  if(i%1024==0){
   row x;memcpy(x,table[i],256);krakken_permute_scalar(x);
   assert(x[0]==i);for(int j=1;j<32;j++)assert(!x[j]);
  }
 }
 for(int h=1;h<(1<<20);h*=2)for(int i=0;i<(1<<20);i++)if(i&h)
  for(int j=0;j<32;j++)table[i][j]^=table[i^h][j];
 for(int i=0;i<(1<<20);i++)if(__builtin_popcount(i)==16)
  assert(fwrite(table[i],256,1,stdout)==1);
}

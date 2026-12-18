#include "../krakken.c"
int main(void){
 uint64_t x[32];
 for(int j=0;j<512;j++){
 memset(x,0,sizeof x); x[4*(j/64)]=UINT64_C(1)<<(j%64);
 tentacle_mds_scalar(x);
 if(fwrite(x,8,32,stdout)!=32)return 1;
 }
 for(int i=0;i<65536;i++){
 memset(x,0,sizeof x); x[0]=i;
 krakken_permute_scalar(x);
 if(fwrite(x+20,8,12,stdout)!=12)return 1;
 }
 return fflush(stdout)!=0;
}

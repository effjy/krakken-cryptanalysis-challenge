#define main grid
#include "08.c"
#undef main
int main(int argc,char **argv){
 (void)grid(argc,argv);
 FILE *f=fopen(argv[1],"ab");assert(f);
 uint8_t m[2],h[32];
 for(int n=0;n<=2;n++)for(int i=0;i<(1<<(8*n));i++){
  m[0]=i;m[1]=i>>8;
  krakken_hash_scalar(h,32,m,n);
  assert(fwrite(h,1,32,f)==32);
 }
 assert(!fclose(f));
 return 0;
}

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <omp.h>
using namespace std;
template<class T> void fwht(T* a,int n){for(int h=1;h<n;h*=2)for(int i=0;i<n;i+=2*h)for(int j=i;j<i+h;j++){T x=a[j],y=a[j+h];a[j]=x+y;a[j+h]=x-y;}}
int main(int argc,char**argv){assert(argc==3);int k=atoi(argv[2]),n=1<<k;assert(k>=8&&k<=22);ifstream in(argv[1],ios::binary);vector<uint8_t> y(n);vector<int16_t> c(size_t(256)*n);int trial=0;cout<<"trial,min,max,max_l1,min_delta,max_delta,tv_delta\n";while(in.read((char*)y.data(),n)){
#pragma omp parallel for schedule(static)
for(int s=1;s<256;s++){vector<int64_t>a(n);for(int i=0;i<n;i++)a[i]=1-2*__builtin_parity(s&y[i]);fwht(a.data(),n);for(auto&v:a)v*=v;fwht(a.data(),n);for(int d=1;d<n;d++){assert(a[d]%n==0);auto v=a[d]/n;assert(v>=-32768&&v<=32767);c[size_t(s)*n+d]=v;}}
int lo=n,hi=0,tv=0,ld=0,hd=0,td=0;
#pragma omp parallel
{int l=n,h=0,t=0,li=0,hi0=0,ti=0;vector<int> block(256*256);
#pragma omp for schedule(static)
for(int start=1;start<n;start+=256){int len=min(256,n-start);for(int s=1;s<256;s++)for(int j=0;j<len;j++)block[j*256+s]=c[size_t(s)*n+start+j];for(int j=0;j<len;j++){int d=start+j;int* a=&block[j*256];a[0]=n;fwht(a,256);int sum=0,l1=0;for(int b=0;b<256;b++){assert(a[b]%256==0);int v=a[b]/256;assert(v>=0&&v%2==0);sum+=v;l1+=abs(v-n/256);if(v<l){l=v;li=d;}if(v>h){h=v;hi0=d;}}assert(sum==n);if(l1>t){t=l1;ti=d;}}}
#pragma omp critical
{if(l<lo||(l==lo&&li<ld)){lo=l;ld=li;}if(h>hi||(h==hi&&hi0<hd)){hi=h;hd=hi0;}if(t>tv||(t==tv&&ti<td)){tv=t;td=ti;}}}
for(int d:{1,3,ld,hd,td,n-1}){array<int,256> hist{};for(int x=0;x<n;x++)hist[y[x]^y[x^d]]++;array<int,256>a{};a[0]=n;for(int s=1;s<256;s++)a[s]=c[size_t(s)*n+d];fwht(a.data(),256);for(int b=0;b<256;b++)assert(a[b]==256*hist[b]);if(d==ld)assert(*min_element(hist.begin(),hist.end())==lo);if(d==hd)assert(*max_element(hist.begin(),hist.end())==hi);if(d==td){int v=0;for(int b:hist)v+=abs(b-n/256);assert(v==tv);}}
cout<<++trial<<','<<lo<<','<<hi<<','<<tv<<','<<ld<<','<<hd<<','<<td<<endl;}
assert(in.eof()&&in.gcount()==0&&trial>0);}

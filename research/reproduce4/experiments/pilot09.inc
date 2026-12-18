int limits[4];
int winner=100,relaxed=100,gap1=100,gap2=100;
long long queries=0;
W tags(W x){return (x&255)|((x>>((s-2)*8)&255)<<8);}
void run(){
 for(int y=0;y<4;y++)for(int k=0;k<65536;k++){
  auto &v=table[y][k];sort(v.begin(),v.end(),[](Entry a,Entry b){return a.cost<b.cost||(a.cost==b.cost&&a.x<b.x);});
 }
 int seen[65536]={},tick=0,costs[65536];W ab[65536][2];
 for(int k=0;k<65536;k++){
  int lo[4],sum=0;
  for(int y=0;y<4;y++){
   auto &v=table[y][k];lo[y]=v.empty()?limits[y]+1:v[0].cost;sum+=lo[y];
  }
  relaxed=min(relaxed,sum);
  for(int y=0;y<4;y++){
   int t=sum-lo[y]+limits[y]+1;gap1=min(gap1,t);
   for(int j=0;j<y;j++)gap2=min(gap2,t-lo[j]+limits[j]+1);
  }
  if(sum>=winner)continue;
  printf("lo %d %d %d %d %d %d\n",k,sum,lo[0],lo[1],lo[2],lo[3]);int mx=0;
  for(int i=0;i<4;i++)if(table[i][k].empty())mx++;
  if(mx)continue;
  tick++;
  for(auto a:table[0][k]){
   if(a.cost+lo[1]+lo[2]+lo[3]>=winner)break;
   for(auto b:table[1][k]){
    int c=a.cost+b.cost;
    if(c+lo[2]+lo[3]>=winner)break;
    int t=tags(a.x^b.x);
    if(seen[t]!=tick||costs[t]>c){seen[t]=tick;costs[t]=c;ab[t][0]=a.x;ab[t][1]=b.x;}
    queries++;
   }
  }
  for(auto a:table[2][k]){
   if(a.cost+lo[0]+lo[1]+lo[3]>=winner)break;
   for(auto b:table[3][k]){
    int c=a.cost+b.cost;
    if(c+lo[0]+lo[1]>=winner)break;
    for(int j=0;j<1;j++){if(k&128)continue;
     int t=tags(a.x^b.x)^(k>>8)^(((k*2+j)&255)<<8);
     if(seen[t]==tick&&costs[t]+c<winner){
      winner=costs[t]+c;
      printf("best %d key %04x low %d rows %lx %lx %lx %lx\n",winner,k,j,ab[t][0],ab[t][1],a.x,b.x);
     }
    }
   }
  }
 }
 printf("limits %d %d %d optimum %d trials %lld\n",relaxed,gap1,gap2,winner,queries);
}

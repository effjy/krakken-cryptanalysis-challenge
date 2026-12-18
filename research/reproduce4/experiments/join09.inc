int limits[4];
int winner=100,relaxed=100,gap1=100,gap2=100;
long long queries=0;
W tags(W x){return (x&255)|((x>>((s-2)*8)&255)<<8);}
void run(){
 for(int y=0;y<4;y++)for(int k=0;k<65536;k++){
  auto &v=table[y][k];sort(v.begin(),v.end(),[](Entry a,Entry b){return a.cost<b.cost||(a.cost==b.cost&&a.x<b.x);});
 }
 struct Duo{W a,b;int cost;}; static vector<Duo> joins[65536];vector<int> dirty;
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
  int target=(s==3?24:s==4?19:14);
  if(sum>=target)continue;
  for(y=0;y<4;y++){
   cap=target-1-sum+lo[y];
   if(cap<=limits[y])continue;
   fixkey=k;auto &v=table[y][k];v.clear();generate();
   sort(v.begin(),v.end(),[](Entry a,Entry b){return a.cost<b.cost;});
   printf("expanded %d %d %d %zu\n",k,y,cap,v.size());
  }
  winner=target;

  int mx=0;
  for(int i=0;i<4;i++)if(table[i][k].empty())mx++;
  if(mx)continue;
  for(int i:dirty)joins[i].clear();dirty.clear();
  for(auto a:table[0][k]){
   if(a.cost+lo[1]+lo[2]+lo[3]>=winner)break;
   for(auto b:table[1][k]){
    int c=a.cost+b.cost;
    if(c+lo[2]+lo[3]>=winner)break;
    int t=tags(a.x^b.x);
    if(joins[t].empty())dirty.push_back(t); joins[t].push_back({a.x,b.x,c});
    queries++;
   }
  }
  for(auto a:table[2][k]){
   if(a.cost+lo[0]+lo[1]+lo[3]>=winner)break;
   for(auto b:table[3][k]){
    int c=a.cost+b.cost;
    if(c+lo[0]+lo[1]>=winner)break;
    for(int j=0;j<2;j++){
     int t=tags(a.x^b.x)^(k>>8)^(((k*2+j)&255)<<8);
     for(auto pair:joins[t])if(pair.cost+c<winner){
      int score=pair.cost+c;
      printf("candidate %d key %04x low %d rows %lx %lx %lx %lx\n",score,k,j,pair.a,pair.b,a.x,b.x);
     }
    }
   }
  }
 }
 printf("limits %d %d %d cutoff %d trials %lld\n",relaxed,gap1,gap2,winner,queries);
}

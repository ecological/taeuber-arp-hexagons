// Audits each visited state before production search branches.
// Rebuild occupied sectors from actual triangle centroids, with no lookup tables.
using Pt=pair<int,int>;
A6 evalpt(int x,int y){return {x,x+y,y,-x,-x-y,-y};}
A6 cv(V v){return evalpt(v[0],v[2]);}
bool in(const A6& v,V b,int scale=1){
 for(int i=0;i<6;i++)if(v[i]>scale*b[i])return false;
 return true;
}
void vertices(V b,set<Pt>& pts){
 // Adjacent normal intersections give vertices even with zero length edges.
 for(int i=0;i<6;i++){
  int j=(i+1)%6;
  auto x=evalpt(1,0),y=evalpt(0,1);
  int det=x[i]*y[j]-x[j]*y[i];assert(det==1);
  int p=b[i]*y[j]-b[j]*y[i],q=b[j]*x[i]-b[i]*x[j];
  assert(in(evalpt(p,q),b));pts.insert({p,q});
 }
}
int freebits(int x,int y,int dep){
 int dx[]={1,0,-1,-1,0,1,1},dy[]={0,1,1,0,-1,-1,0};
 int m=0;
 for(int i=0;i<6;i++){
    A6 c=evalpt(3*x+dx[i]+dx[i+1],3*y+dy[i]+dy[i+1]);
    if(!in(c,board,3))continue;
    bool used=false;for(int h=0;h<dep;h++)if(in(c,placed[h],3)){assert(!used);used=true;}
    if(!used)m|=1<<i;
 }
 return m;
}
long long states_a=0,wedges_a=0,candidates_a=0,legal_a=0;
void audit(int dep,Mask& fresh){
 ++states_a;
 set<Pt> pts;vertices(board,pts);
 set<int> used;
 for(int t=0;t<dep;t++){
    vertices(placed[t],pts);
    assert(used.insert(ts[sel[t]].id).second);
 }
 map<Pt,int> want,got;
 for(auto [x,y]:pts){
   int m=freebits(x,y,dep);
   int changes=0;for(int d=0;d<6;d++)changes+=((m>>d)^(m>>((d+1)%6)))&1;
   if(m&&!(changes==2&&__builtin_popcount(m)==3))want[{x,y}]=m;
 }
 auto &f=fronts[dep];
 for(int i=0;i<f.n;i++){
   auto p=f.a[i];assert(got.emplace(Pt{p.v[0],p.v[2]},p.free).second);
   for(int h=0;h<6;h++)assert(cv(p.v)[h]==p.v[h]);
 }
 assert(want==got);
 int gaps=0;
 for(auto [pt,m]:want)for(int d=0;d<6;d++){
   int w=0;
   if(!(m&(1<<((d+5)%6))))while(w<6&&(m&(1<<((d+w)%6))))w++;
   assert(((gap1[m]>>d)&1)==(w==1));assert(((gap2[m]>>d)&1)==(w==2));
   if(w<1||w>2)continue;
   gaps++;wedges_a++;
   A6 v=evalpt(pt.first,pt.second);
   Pick best;
   bool yes=w==1?test<1>(dep,makeV(v),d,fresh,best):
       (nw==4?test<4>(dep,makeV(v),d,fresh,best):test<5>(dep,makeV(v),d,fresh,best));
   int count=0;
   for(int i=0;i<(int)ts.size();i++){
      candidates_a++;
      auto &t=ts[i];A6 b=v;
      for(int h=0;h<6;h++)b[(h+d)%6]+=t.b[h];
      bool fits=(w==2||t.b[3]==0)&&!used.count(t.id)&&in(b,board);
      for(int h=0;h<dep&&fits;h++){
         bool separate=false;
         for(int s=0;s<6;s++)if(b[s]+placed[h][(s+3)%6]<=0)separate=true;
         if(!separate)fits=false;
      }
      if(fits){
       assert(okay(makeV(b))==valid(b));
       if(v[(d+4)%6]==n&&v[(d+5)%6]==n&&ranks.at(canon(t.b))<root)fits=false;
      }
      bool reported=yes&&(best.w.u[i/64]>>(i%64)&1);
      assert(reported==fits);count+=fits;
   }
   assert(yes==(count!=0));if(yes)assert(count==best.sz);legal_a+=count;
 }
 assert(gaps);
}


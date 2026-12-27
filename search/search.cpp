// Convex corner exact cover on a triangular grid, C++17.
#include<bits/stdc++.h>
using namespace std;
using U=uint64_t;
using A6=array<int,6>;
const int MAXN=600, DD=2*MAXN+2;
struct Tile{A6 b; int id;};
int n,A,k,nw,ac,group=0,groups=1,root;
bool touches(const A6&b){
    for(int d=0;d<6;++d)if(b[d]==n&&b[(d+1)%6]==n)return true;
    return false;
}

vector<Tile> ts,pathT;
vector<U> ok,cls,table;
vector<vector<U>> sets;
long long nodes=0,lim=0;
bool hit,stop;
int rot(int m,int d){return ((m<<d)|(m>>(6-d)))&63;}
int side(const A6 &b,int d){return b[d]+b[(d+4)%6]-b[(d+5)%6];}
A6 point(const A6& b,int d){
  int i=(d+5)%6,j=(d+4)%6;
  int x=b[i]-b[j],y=-b[i]; A6 a{x,x+y,y,-x,-x-y,-y},r;
  for(int h=0;h<6;++h)r[(h+d)%6]=a[h];
  return r;
}
int inside(const A6& v,const A6& b){
  int m=63;
  for(int i=0;i<6;i++){
    if(v[i]>b[i])return 0;
    if(v[i]==b[i])m&=rot(14,i);
  }
  return m;
}
const U* le(int i,int t){return &table[(i*DD+clamp(t+1,0,2*n+1))*nw];}

map<A6,int> ranks;
vector<int> starts;
vector<vector<U>> allow;
A6 canon(A6 q){return max(q,A6{q[3],q[2],q[1],q[0],0,0});}
auto key(A6 q){return make_tuple(-int(q[0]>0&&q[1]>q[0])-int(q[3]>0&&q[2]>q[3]),-q[0]-q[3],q);}
void prepare(){
 vector<A6> qs;
 for(auto t:ts){
    auto b=t.b;
    if(b[0]<=n&&b[3]<=n&&b[1]<=2*n&&b[2]<=2*n)qs.push_back(canon(b));
 }
 sort(qs.begin(),qs.end(),[](A6 a,A6 b){return key(a)<key(b);});
 qs.erase(unique(qs.begin(),qs.end()),qs.end());
 for(auto b:qs)ranks.emplace(b,ranks.size());
 starts.assign(qs.size(),-1);
 allow.assign(qs.size(),vector<U>(nw,0));
 for(int i=0;i<(int)ts.size();++i){
   A6 q=ts[i].b;
   auto it=ranks.find(canon(q));if(it==ranks.end())continue;
   if(q==canon(q))starts[it->second]=i;
   for(int r=0;r<=it->second;r++)allow[r][i/64]|=U(1)<<(i%64);
 }
 for(int i:starts)assert(i>=0);
}
bool valid(const A6&b){
 for(int d=0;d<6;d++)if(b[(d+4)%6]==n&&b[(d+5)%6]==n){
    A6 q={b[d],b[(d+1)%6]+n,b[(d+2)%6]+n,b[(d+3)%6],0,0};
    if(ranks.at(canon(q))<root)return false;
 }
 return true;
}
struct Pick{int sz=INT_MAX,d=0;A6 v{};};
void test(int dep,int d,int angle,const A6& v,Pick& best,vector<U>& out){
  int B=angle==1?(ac+63)/64:nw;
  if(!B){best.sz=0;return;}
  int r[6];for(int i=0;i<6;i++)r[i]=(d+i)%6;
  vector<U>&tmp=sets[k+1];
  auto p=le(0,n-v[r[0]]),q=le(1,n-v[r[1]]),s=le(2,n-v[r[2]]),t=le(3,n-v[r[3]]);
  for(int i=0;i<B;i++)tmp[i]=p[i]&q[i]&s[i]&t[i]&ok[i];
  if(v[r[4]]==n&&v[r[5]]==n)for(int i=0;i<B;i++)tmp[i]&=allow[root][i];
  if(angle==1&&(ac%64))tmp[B-1]&=(U(1)<<(ac%64))-1;
  for(int j=dep-1;j>=0;--j){
    auto &z=pathT[j].b;
    if(v[r[1]]>=z[r[1]]||v[r[2]]>=z[r[2]])continue;
    auto a=le(0,-z[r[3]]-v[r[0]]),b=le(1,-z[r[4]]-v[r[1]]),
         c=le(2,-z[r[5]]-v[r[2]]),f=le(3,-z[r[0]]-v[r[3]]);
    for(int i=0;i<B;i++)tmp[i]&=(a[i]|b[i]|c[i]|f[i]);
  }
  int sz=0;for(int i=0;i<B;i++)sz+=__builtin_popcountll(tmp[i]);
  if(sz<best.sz){
    best={sz,d,v};
    copy(tmp.begin(),tmp.begin()+B,out.begin());fill(out.begin()+B,out.end(),0);
  }
}
void dfs(int dep){
  if(dep==k){hit=true;return;}
  if(++nodes>lim&&lim){stop=true;return;}
  Pick best;auto &out=sets[dep];
  A6 board{n,n,n,n,n,n};
  for(int j=dep-1;j>=-1;--j){
    const auto &b=j<0?board:pathT[j].b;
    for(int i=0;i<6;i++){
      if(side(b,i)<=0)continue;
      A6 v=point(b,i);
      int m=inside(v,board);
      for(int a=dep-1;a>=0&&m;--a)m&=~inside(v,pathT[a].b);
      int starts=m&~rot(m,1);
      while(starts){
        int d=__builtin_ctz(starts);starts&=starts-1;
        int x=rot(m,6-d);
        if((x&7)==7)continue;
        test(dep,d,(x&2)?2:1,v,best,out);
        if(!best.sz)return;
      }
      if(best.sz==1)break;
    }
    if(best.sz<=1)break;
  }
  if(best.sz==INT_MAX)throw logic_error("no convex corner");
  for(int a=0;a<nw;a++)for(U bits=out[a];bits;bits&=bits-1){
    int idx=64*a+__builtin_ctzll(bits);auto &t=ts[idx];

    Tile &q=pathT[dep];q.id=t.id;
    for(int i=0;i<6;++i){int h=(i+best.d)%6;q.b[h]=best.v[h]+t.b[i];}
    if(!dep){
       if(idx%groups!=group)continue;
       if(t.b[3] && t.b[3]>t.b[0])continue;
       root=t.id;
       if(getenv("TRACE")) cerr<<idx<<" "<<root<<" "<<nodes<<endl;
    }
    else if(!valid(q.b))continue;
    const U* x=&cls[t.id*nw];
    for(int i=0;i<nw;i++)ok[i]^=x[i];
    dfs(dep+1);
    if(hit||stop)return;
    for(int i=0;i<nw;i++)ok[i]^=x[i];
  }
}
void run(vector<A6> &lst){
  k=6*n*n/A;
  map<array<int,4>,int> ids;
  ts.clear();ac=0;
  sort(lst.begin(),lst.end(),[](const A6& u,const A6& v){return u[3]<v[3];});
  for(auto &b:lst){
    int w=b[0]+b[3],h=b[2]+b[5],z=b[1]+b[4];
    int S=b[0]+b[2]+b[4],T=b[1]+b[3]+b[5];
    array<int,4>key{w,h,z,min(S,T)};
    sort(key.begin(),key.begin()+3);
    int id=ids.emplace(key,(int)ids.size()).first->second;
    ts.push_back({b,id});
    ac+=b[3]==0;
  }
  int m=ts.size();nw=(m+63)/64;

  if((int)ids.size()<k){cout<<"classes 0 0"<<endl;return;}
  auto tick=clock();nodes=0;hit=stop=false;
  ok.assign(nw,~U(0));cls.assign(ids.size()*nw,0);
  table.assign(4*DD*nw,0);
  for(int j=0;j<m;j++){
    U bit=U(1)<<(j%64); int c=j/64;
    cls[ts[j].id*nw+c]|=bit;
    for(int d=0;d<4;d++)for(int t=ts[j].b[d];t<=2*n;t++)
      table[(d*DD+t+1)*nw+c]|=bit;
  }
  pathT.resize(k);sets.assign(k+2,vector<U>(nw));

  prepare();
  cerr<<A<<" "<<k<<" "<<ids.size()<<" "<<m<<" "<<starts.size()<<endl;
  while(cin>>root){
   int idx=starts.at(root);auto t=ts[idx];
   pathT[0]=t;pathT[0].b[1]-=n;pathT[0].b[2]-=n;pathT[0].b[4]=pathT[0].b[5]=n;
   fill(ok.begin(),ok.end(),~U(0));
   for(int i=0;i<nw;i++)ok[i]^=cls[t.id*nw+i];
   nodes=0;stop=hit=false;
   tick=clock();
   if(valid(pathT[0].b))dfs(1);
   cout<<root<<" "<<nodes<<" "<<(hit?"yes":stop?"limit":"none")<<" "<<(clock()-tick)*1.e-6<<" "<<idx<<" "<<t.id;
   for(int x:t.b)cout<<" "<<x;
   cout<<endl;
   if(hit){for(auto q:pathT){for(auto x:q.b)cout<<x<<" ";cout<<endl;}return;}
  }
}
int main(int argc,char** argv){
  if(argc<2){cerr<<"Use: sweep side [node_limit [area]]\n";return 1;}
  if(argc>5){group=stoi(argv[4]);groups=stoi(argv[5]);}n=stoi(argv[1]); if(argc>2)lim=stoll(argv[2]); int one=argc>3?stoi(argv[3]):0;
  if(n<1||n>MAXN)throw logic_error("side out of range");
  int V=6*n*n;
  map<int,vector<A6>> all;
  for(int w=1;w<=2*n;w++)for(int h=1;h<=2*n;h++){
    for(int a=0;a<=min(w-1,h);a++)for(int b=0;b<=min(w,h);b++){
      int ar=2*w*h-a*a-b*b;
      if(ar<=0||ar>V/2||V%ar||(one&&one!=ar))continue;
      if(w+h-a-b>2*n||max(w+h-a,w+h-b)>3*n)continue;
      all[ar].push_back({w-a,w+h-a-b,h,a,0,0});
    }
  }
  for(auto &[ar,lst]:all){A=ar;run(lst);}
}


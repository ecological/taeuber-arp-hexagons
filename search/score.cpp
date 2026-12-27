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
auto key(A6 q){
 int score=q[3]?(int(q[0]==q[1])+int(q[2]==q[3])):0;
 return make_tuple(score==1?0:score==2?1:2,-q[0]-q[3],q);
}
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
#include <immintrin.h>
using B=signed char;
struct V{
 B x[8];
 inline int operator[](int i)const{return x[i];}
 inline __m128i vv()const{return _mm_loadl_epi64((const __m128i*)x);}
};
V makeV(A6 a){V c={};for(int i=0;i<6;i++)c.x[i]=a[i];return c;}
V add(V a,V b){
 V c;_mm_storel_epi64((__m128i*)c.x,_mm_add_epi8(a.vv(),b.vv()));return c;
}
struct Mask{U u[8];};
struct Node{V v;int free;};
struct Front{int n;Node a[256];};
struct Orient{V b; V vertices[6];int nv;int id;};
int ang[64],gap1[64],gap2[64];
alignas(64) Mask masks[4][200], options[600],flags[600];
Orient shapes[600][6];
V placed[40],board;
Front fronts[40];
int sel[40];
U acute;
int around(V v,V b){
 if(_mm_cmpgt_epi8_mask(v.vv(),b.vv()))return 0;
 return ang[_mm_cmpeq_epi8_mask(v.vv(),b.vv())&63];
}
void init(){
 assert(ts.size()<=512&&nw<=8&&ac<64&&k<=38&&n<=48);
 acute=(U(1)<<ac)-1;
 for(int m=0;m<64;m++){
   int a=63;for(int j=0;j<6;j++)if(m>>j&1)a&=rot(14,j);ang[m]=a;
   for(int j=0;j<6;j++){
     int t=rot(m,6-j);
     if((t&35)==1)gap1[m]|=1<<j;
     if((t&39)==3)gap2[m]|=1<<j;
   }
 }
 A6 full={n,n,n,n,n,n};board=makeV(full);
 for(int d=0;d<6;++d){
   V v=makeV(point(full,d));
   fronts[0].a[d]={v,around(v,board)};
 }
 fronts[0].n=6;
 for(int i=0;i<(int)ts.size();i++)for(int j=0;j<6;j++){
   A6 a;for(int h=0;h<6;h++)a[(h+j)%6]=ts[i].b[h];
   Orient &o=shapes[i][j];o.b=makeV(a);o.id=ts[i].id;
   for(int h=0;h<6;h++)if(side(a,h)>0)o.vertices[o.nv++]=makeV(point(a,h));
 }
 for(int i=0;i<4;i++)for(int d=-96;d<=96;d++)for(int j=0;j<nw;j++)masks[i][96+d].u[j]=le(i,d)[j];
 for(int i=0;i<(int)starts.size();i++)for(int j=0;j<nw;j++)options[i].u[j]=allow[i][j];
 for(int i=0;i<(int)cls.size()/nw;i++)for(int j=0;j<nw;j++)flags[i].u[j]=cls[i*nw+j];
}
inline void append(Front& f,V v,int m){
 if(m&&m!=7&&m!=14&&m!=28&&m!=56&&m!=49&&m!=35){
   assert(f.n<256);f.a[f.n++]={v,m};
 }
}
bool okay(V b){
  int eq=_mm_cmpeq_epi8_mask(b.vv(),board.vv())&63;
  if(!(eq&rot(eq,1)))return true;
  A6 a;for(int i=0;i<6;i++)a[i]=b[i];return valid(a);
}
bool push(int dep,V y,int d,int i){
 auto &sh=shapes[i][d];
 V b=add(y,sh.b);
 if(!okay(b))return false;
 placed[dep]=b;sel[dep]=i;
 auto &fo=fronts[dep], &fn=fronts[dep+1];fn.n=0;
 for(int r=0;r<fo.n;r++){
   Node p=fo.a[r];
   int h=around(p.v,b);
   if(!h)fn.a[fn.n++]=p;
   else if(__builtin_popcount(h)==3)append(fn,p.v,p.free&~h);
 }
 for(int r=0;r<sh.nv;r++){
   V v=add(y,sh.vertices[r]);
   int m=around(v,board)&~around(v,b);
   for(int j=dep-1;j>=0&&m;j--)m&=~around(v,placed[j]);
   append(fn,v,m);
 }
 return true;
}
struct Pick{int sz=INT_MAX,d;V v;Mask w;};
template<int W> inline bool test(int dep,V v,int i,Mask &fresh,Pick& best){
 const int j=(i+1)%6,l=(i+2)%6,u=(i+3)%6,f=(i+4)%6,g=(i+5)%6;
 auto &p=masks[0][96+n-v[i]],&q=masks[1][96+n-v[j]],&s=masks[2][96+n-v[l]],&t=masks[3][96+n-v[u]];
 Mask tmp;
 bool full=(v[f]==n&&v[g]==n);
 for(int r=0;r<W;++r)tmp.u[r]=p.u[r]&q.u[r]&s.u[r]&t.u[r]&fresh.u[r]&(full?options[root].u[r]:~U(0));
 if(W==1)tmp.u[0]&=acute;
 for(int h=dep-1;h>=0;--h){
    auto z=placed[h];
    if(v[j]>=z[j]||v[l]>=z[l])continue;
    auto &a=masks[0][96-z[u]-v[i]],&b=masks[1][96-z[f]-v[j]],&c=masks[2][96-z[g]-v[l]],&e=masks[3][96-z[i]-v[u]];
    for(int r=0;r<W;++r)tmp.u[r]&=(a.u[r]|b.u[r]|c.u[r]|e.u[r]);
    if(W==1&&!tmp.u[0])return false;
 }
 int sz=0;for(int r=0;r<W;++r)sz+=__builtin_popcountll(tmp.u[r]);
 if(sz==0)return false;
 if(sz<best.sz){
    best.sz=sz;best.d=i;best.v=v;
    for(int r=0;r<W;++r)best.w.u[r]=tmp.u[r];
    for(int r=W;r<nw;++r)best.w.u[r]=0;
 }
 return true;
}
template<int W> void dfs(int dep,Mask& fresh){
 if(dep==k){hit=true;return;}
 if(++nodes>lim&&lim){stop=true;return;}
 Pick best;
 auto& f=fronts[dep];
 for(int i=f.n-1;i>=0;--i){
  Node p=f.a[i];
  for(int bits=gap1[p.free];bits;bits&=bits-1)if(!test<1>(dep,p.v,__builtin_ctz(bits),fresh,best))return;
  for(int bits=gap2[p.free];bits;bits&=bits-1)if(!test<W>(dep,p.v,__builtin_ctz(bits),fresh,best))return;
  if(best.sz==1)break;
 }
 assert(best.sz!=INT_MAX);
 for(int a=0;a<W;a++)for(U bits=best.w.u[a];bits;bits&=bits-1){
   int idx=64*a+__builtin_ctzll(bits);
   if(!push(dep,best.v,best.d,idx))continue;
   Mask nf;
   for(int i=0;i<W;i++)nf.u[i]=fresh.u[i]^flags[ts[idx].id].u[i];
   dfs<W>(dep+1,nf);
   if(hit||stop)return;
 }
}
void start(int idx){
 if(!push(0,fronts[0].a[0].v,0,idx))return;
 Mask fresh;
 for(int j=0;j<nw;j++)fresh.u[j]=~flags[ts[idx].id].u[j];
 if(nw==4)dfs<4>(1,fresh);
 else if(nw==5)dfs<5>(1,fresh);
 else abort();
 if(hit)for(int i=0;i<k;i++)for(int j=0;j<6;j++)pathT[i].b[j]=placed[i][j];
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

  prepare();init();
  cerr<<A<<" "<<k<<" "<<ids.size()<<" "<<m<<" "<<starts.size()<<endl;
  while(cin>>root){
   int idx=starts.at(root);auto t=ts[idx];
   pathT[0]=t;pathT[0].b[1]-=n;pathT[0].b[2]-=n;pathT[0].b[4]=pathT[0].b[5]=n;
   fill(ok.begin(),ok.end(),~U(0));
   for(int i=0;i<nw;i++)ok[i]^=cls[t.id*nw+i];
   nodes=0;stop=hit=false;
   tick=clock();
   start(idx);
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


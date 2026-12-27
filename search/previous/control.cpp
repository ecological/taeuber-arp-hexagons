// Supply only allowed templates to the production symmetry-reduced placement search.
// Build all orientations from nine shapes and discard all placement information.
#define main original_entry
#include "corners.cpp"
#undef main
int main(){
    n=504; A=169344;
    string s;
    set<A6> uniq;
    while(getline(cin,s)){
        istringstream in(s);string label;in>>label;
        if(label!="piece")continue;
        int l,r,b,t,p,q;in>>l>>r>>b>>t>>p>>q;
        A6 v{r,q,t,-l,-p,-b};
        for(int flip=0;flip<2;++flip){
            reverse(v.begin(),v.end());
            for(int i=0;i<6;++i){
                rotate(v.begin(),v.begin()+1,v.end());
                int w=v[0]+v[3],h=v[2]+v[5],a=v[3]+v[5]-v[4],c=v[0]+v[2]-v[1];
                assert(2*w*h-a*a-c*c==A);
                if(w>a)uniq.insert({w-a,w+h-a-c,h,a,0,0});
            }
        }
    }
    vector<A6> allowed(uniq.begin(),uniq.end());
    run(allowed);
    return !hit;
}

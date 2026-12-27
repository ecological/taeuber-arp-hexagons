"""Build portable scalar equivalents. Optional --audit adds state and mask checks."""
import sys,subprocess
from pathlib import Path
def replace(src,p,q,r):
    a=src.index(p)
    b=src.index(q,a)
    return src[:a]+r+'\n'+src[b:]
for name in ['score','v2']:
    code=Path(name+'.cpp').read_text()
    if '--simd' not in sys.argv:
        code=code.replace('#include <immintrin.h>', '')
        code=replace(code,' inline __m128i','};','')
        code=replace(code,'V add(','struct Mask','V add(V a,V b){for(int i=0;i<6;i++)a.x[i]+=b.x[i];return a;}')
        code=replace(code,'int around(','void init()',"""int around(V v,V b){
 int out=63;for(int i=0;i<6;i++){if(v[i]>b[i])return 0;if(v[i]==b[i])out&=rot(14,i);}return out;
}""")
        code=replace(code,'bool okay(','bool push(','''bool okay(V b){
 A6 a;for(int i=0;i<6;i++)a[i]=b[i];return valid(a);
}''')
    if '--audit' in sys.argv:
        code=code.replace('template<int W> void dfs',Path('audit.inc').read_text()+'\ntemplate<int W> void dfs')
        code=code.replace(' Pick best;\n auto& f=fronts[dep];',' audit(dep,fresh);\n Pick best;\n auto& f=fronts[dep];')
        assert 'audit(dep,fresh);' in code
        code=code.replace('run(lst);','''run(lst);cerr<<"Checked "<<states_a<<" states, "<<wedges_a<<" wedges, "<<candidates_a<<" candidate tests and "<<legal_a<<" admitted placements."<<endl;''')
    flags=['-march=native'] if '--simd' in sys.argv else []
    out=name+('_simd' if flags else '_portable')+('_check' if '--audit' in sys.argv else '')
    subprocess.run(['g++','-O3','-std=c++17',*flags,'-x','c++','-','-o',out],input=code,text=True,check=True)
    if '--audit' in sys.argv:
        for area,roots in ([(432,22)] if name=='score' else [(432,121),(576,159)]):
            subprocess.run(['./'+out,'48','36',str(area)],input=''.join(str(q)+'\n' for q in range(roots)),text=True,stdout=subprocess.DEVNULL,check=True)


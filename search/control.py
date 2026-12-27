"""Positive control for the unchanged side-48 placement routines.
Strip positions, orientation and labels from 13 unequal-area shapes. No search placement is supplied.
"""
from pathlib import Path
import csv,tempfile,subprocess,sys
sys.path.insert(0,str(Path('../proof').resolve()))
from certify import check
from audit import word
if not __debug__:raise SystemExit('Assertions required')
def keys():
    out=set()
    with open('../proof/control.csv') as f:
        next(f)
        for row in csv.reader(f):
            n,i,area,l,r,b,t,p,q=map(int,row)
            v=r,-p,t,-l,q,-b
            out.add(word(v))
    assert len(out)==13
    return out
def templates():
    # Use canonical edge words alone to reconstruct shapes, by walking lattice sides.
    dx=(0,-1,-1,0,1,1);dy=(1,1,0,-1,-1,0)
    allowed=set()
    for u in keys():
        for v in [u,u[::-1]]:
            for j in range(6):
                e=v[j:]+v[:j]
                if not e[5]:continue
                x=y=0
                pts=[]
                for i in (5,0,1,2,3,4):
                    x+=e[i]*dx[i];y+=e[i]*dy[i]
                    pts.append((x,x+y,y,-x,-x-y,-y))
                assert x==y==0
                t=tuple(map(max,zip(*pts)))
                assert t[4:]==(0,0) and word(t)==u
                allowed.add(t)
    return sorted(allowed)
check('../proof/control.csv')
L=templates()
print('Templates supplied',len(L))
for name,ww in [('score',4),('v2',5)]:
    # The area parameter in run() is used only to set k. Pad to the requested
    # machine-word width by an impossible template of span 97 on a board of span 96.
    src=Path(name+'.cpp').read_text().split('int main(')[0]
    code=src+"""
int main(){
 n=48; A=1063;
 vector<A6> shapes={"""+','.join('{'+','.join(map(str,t))+'}' for t in L)+"""};
 while(shapes.size() < """+str(64*ww-63)+""")shapes.push_back({96,96,1,1,0,0});
 run(shapes);
 return !hit;
}
"""
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/try'
        subprocess.run(['g++','-O3','-march=native','-std=c++17','-x','c++','-','-o',exe],input=code,text=True,check=True)
        res=subprocess.run([exe],input=''.join(str(i)+'\n' for i in range(len(L))),text=True,capture_output=True,check=True)
        Path(name+'_control.log').write_text(res.stdout)
        rows=res.stdout.splitlines()
        print(name,'terminal rank',rows[-14])
        assert 'yes' in rows[-14]
        match=set()
        with open(name+'_recovered.csv','w') as f:
            out=csv.writer(f,lineterminator='\n')
            out.writerow('side tile area xmin xmax ymin ymax zmin zmax'.split())
            for i,line in enumerate(rows[-13:],1):
                a=tuple(map(int,line.split()))
                match.add(word(a))
                r,s,t,l,p,b=a
                area=2*(r+l)*(t+b)-(l+b-p)**2-(r+t-s)**2
                out.writerow([48,i,area,-l,r,-b,t,-s,p])
        assert match==keys()
        check(name+'_recovered.csv')


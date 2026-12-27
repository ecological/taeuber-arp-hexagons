"""Recover the choices underlying the two largest-branch replays from C++.
Uses only the first two search steps plus the per-worker logs. Use matching GCC ordering.
"""
import subprocess,tempfile,csv
from pathlib import Path
if not __debug__:raise RuntimeError("Assertions required")
s=Path('v2.cpp').read_text()
marker='if(!push(dep,best.v,best.d,idx))continue;'
assert s.count(marker)==1
s=s.replace(marker,marker+"""
   cerr<<"BRANCH "<<dep<<" "<<idx;
   for(auto t:ts[idx].b)cerr<<" "<<t;
   cerr<<endl;
   if(dep!=1||idx!=28)continue;
""")
s=s.replace('template<int W> void dfs',Path('audit.inc').read_text()+'\ntemplate<int W> void dfs')
s=s.replace(' Pick best;\n auto& f=fronts[dep];',' audit(dep,fresh);\n Pick best;\n auto& f=fronts[dep];')
assert 'audit(dep,fresh);' in s
with tempfile.TemporaryDirectory() as t:
    exe=t+'/check'
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-x','c++','-','-o',exe],input=s,text=True,check=True)
    proc=subprocess.run([exe,'48','0','576'],input='91\n',text=True,capture_output=True,check=True)
items={1:{},2:{}}
for line in proc.stderr.splitlines():
    if line.startswith('BRANCH '):
        h,i,*q=map(int,line.split()[1:])
        assert i not in items[h]
        items[h][i]=tuple(q)
assert items[1][28]==(24,24,24,0,0,0)
def tested(filename,h):
    a=Path(filename).read_text().splitlines()
    assert list(map(int,a[0].split()[3:]))==list(items[h])
    rec={}
    for entry in a[1:-1]:
        i,outcome,n=entry.split()
        i=int(i)
        assert outcome=='none' and i not in rec
        rec[i]=int(n)
    assert set(rec)==set(items[h])
    total=sum(rec.values())+1
    assert a[-1]==f'Finished {len(rec)} of {len(rec)} nodes {total}'
    print(filename,'verified all',len(rec),'choices. Total',total)
    return total,rec
top,rows=tested('branches91.log',1)
sub,_=tested('third91.log',2)
assert sub==rows[28]
with open('ordinary576.csv') as f:
    rank=next(a for a in csv.DictReader(f) if int(a['rank'])==91)
    assert int(rank['nodes'])==top and rank['result']=='none'
print('Split counts agree with both undivided traversals.')


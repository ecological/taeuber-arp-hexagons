"""Audit the six disjoint groups of the side 40 area 320 run using the local C++ standard library's template order."""
from pathlib import Path
import tempfile,subprocess,os
if not __debug__:raise RuntimeError("Assertions required")
p=Path('corners.cpp').read_text()
mark='if(getenv("TRACE")) cerr<<idx<<" "<<root<<" "<<nodes<<endl;'
assert p.count(mark)==1
# Visit candidate roots in one unpartitioned group. Never enter the recursion.
with tempfile.TemporaryDirectory() as t:
    f=Path(t)/'roots.cpp'
    f.write_text(p.replace(mark,mark+' continue;'))
    exe=str(f.with_suffix(''))
    subprocess.run(['g++','-O3','-march=native','-std=c++17',str(f),'-o',exe],check=True)
    log=subprocess.run([exe,'40','0','320'],env=dict(os.environ,TRACE='1'),capture_output=True,text=True,check=True)
roots=[tuple(map(int,row.split()[:2])) for row in log.stderr.splitlines()]
assert roots and len(roots)==len(set(roots))
print('Eligible roots',len(roots))
for g in range(6):
    r=Path('logs/320/t'+str(g))
    expected=[pair for pair in roots if pair[0]%6==g]
    print(g,len(expected),expected[-1])
    if r.is_file():
        rows=[tuple(map(int,row.split())) for row in r.read_text().splitlines()]
        assert all(c[2]<d[2] for c,d in zip(rows,rows[1:]))
        assert [row[:2] for row in rows]==expected, 'Check compiler / template ordering before comparing traces.'
        summary=r.with_name('p'+str(g)).read_text().split()
        assert summary[6]=='none' and int(summary[7])>rows[-1][2]
        print('Trace and result checked')

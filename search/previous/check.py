"""Recount shape inventories independently of either DFS and verify result coverage.
Run from search/ after extracting the archive. Requires Python 3.10+.
"""
from pathlib import Path
from math import isqrt
from collections import Counter
import csv
if not __debug__:raise RuntimeError("Assertions required")

def classes(n):
    # Sorted spans u<=v<=w. The two clips have sum u+v-w.
    out=Counter()
    V=6*n*n
    for u in range(1,2*n+1):
        for v in range(u,2*n+1):
            for c in range(max(0,u+v-3*n),u//2+1):
                # c is the smaller clip. w>=v means d+c<=u.
                for d in range(c,min(u-c,2*n)+1):
                    if u+v-c-d>2*n:continue
                    a=2*u*v-c*c-d*d
                    if a>0 and a<V and V%a==0:out[a]+=1
    return out

def status(n):
    with open('logs/'+str(n)+'.log') as file:
        rec={int(row[1]):row for row in map(str.split,file)}
    V=6*n*n
    assert len(rec)==len(Path('logs/'+str(n)+'.log').read_text().splitlines())
    allareas=[a for a in range(1,V) if V%a==0]
    assert sorted(rec)==allareas
    expected=classes(n)
    for a,r in rec.items():
        assert list(map(int,r[:4]))==[n,a,V//a,expected[a]]
        assert r[6] in ('none','classes','limit')
        assert (r[6]=='classes')==(expected[a]<V//a)
    for ext in Path('logs').glob(str(n)+'_*.log'):
        area=int(ext.stem.split('_')[-1])
        big=ext.read_text().split()
        assert big[:6]==rec[area][:6] and big[6] in ('none','limit')
        assert rec[area][6]=='limit' and int(big[7])>=int(rec[area][7])
        rec[area]=big
    if n==40:
        if Path('logs/320').is_dir():
            for i in range(6):
                part=Path('logs/320/p'+str(i)).read_text().split()
                assert part[:6]==rec[320][:6] and part[6]=='none'
            rec[320][6]='none'
    unknown=[V//a for a,r in rec.items() if r[6]=='limit']
    return (n,len(allareas),sum(expected[a]>=V//a for a in rec),
           'partial' if unknown else 'excluded',' '.join(map(str,sorted(unknown))))
if __name__=='__main__':
    with open('summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['side','proper divisors','searched','status','unresolved counts'])
        for n in range(1,50):
            a=status(n)
            print(a,flush=True)
            w.writerow(a)

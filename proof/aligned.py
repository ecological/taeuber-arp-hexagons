"""Integral cells of a rational-step power diagram. Python 3.10+. No external dependencies.
python3 aligned.py 10000 108 examples/10000.csv
The practical values of m are larger than the asymptotic proof prescribes.
"""
import csv,sys
from collections import Counter
from random import Random
if not __debug__:raise SystemExit('Assertions must be enabled')
D=((2,-1),(1,1),(-1,2),(-2,1),(-1,-1),(1,-2))
def radius(p):
    x,y=p
    return max(abs(x),abs(y),abs(x+y))
def B(p):
    i,j=p
    assert (i-j)%3==0
    return (i*i+i*j+j*j)//3
def gen(n,m,seed=17,maxround=1200):
    assert m%3==0 and m>=3 and n>=3*m
    ps=[(i,j) for i in range(-m,m+1) for j in range(max(-m,-m-i),min(m,m-i)+1) if (i-j)%3==0]
    assert len(ps)==m*m+m+1
    nbr={(i,j):tuple((i+a,j+b) for a,b in D) for i,j in ps}
    hood={p:frozenset([p,*[q for q in nbr[p] if q in nbr]]) for p in ps}
    base={p:n*B(p)//m for p in ps}
    R=Random(seed);U=n//(3*m)
    h={p:base[p]-R.randrange(U) for p in ps}
    def cell(p):
        t=[min(n,h[q]-h[p]) if q in h else n for q in nbr[p]]
        # Tighten bounds representing missing edges. Board normals at a corner
        # can force both of the redundant lines on its two flanks.
        for _ in range(3):
            t=[min(t[d],t[d-1]+t[(d+1)%6]) for d in range(6)]
        e=[t[d-1]+t[(d+1)%6]-t[d] for d in range(6)]
        assert min(e)>=0 and e.count(0)==(2 if radius(p)==m else 0)
        area=sum(x*y for x,y in zip(t,e))
        assert 8*n*n<=9*m*m*area<=96*n*n
        key=tuple(sorted(t[d]+t[d+3] for d in range(3)))+(min(sum(t[::2]),sum(t[1::2])),)
        return key,area,(-t[3],t[0],-t[5],t[2],-t[1],t[4]),6-e.count(0)
    tiles={};update=set(ps);events=0
    for rnd in range(maxround+1):
        for p in update:tiles[p]=cell(p)
        seen={};redraw=set()
        for p in ps:
            q=seen.setdefault(tiles[p][0],p)
            if q==p:continue
            bad=hood[p]|hood[q]
            if not redraw.isdisjoint(bad):continue
            redraw.update(bad)
            events+=1
        if not redraw:
            data=[tiles[p] for p in ps]
            areas=[t[1] for t in data]
            assert sum(areas)==6*n*n and len(seen)==len(ps)
            assert max(areas)<=12*min(areas)
            assert Counter(t[3] for t in data)=={4:2*m,6:m*m-m+1}
            print(n,m,U,len(data),min(areas),max(areas),max(areas)-min(areas),2*m,m*m-m+1,rnd,events,flush=True)
            return data
        update=set()
        for p in sorted(redraw):
            h[p]=base[p]-R.randrange(U)
            update.update(hood[p])
    raise RuntimeError('Round cap exceeded')
def write(path,n,data):
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('side tile area xmin xmax ymin ymax zmin zmax'.split())
        for i,t in enumerate(data,1):
            w.writerow([n,i,t[1],*t[2]])
if __name__=='__main__':
    n,m=map(int,sys.argv[1:3])
    data=gen(n,m,*map(int,sys.argv[4:]))
    write(sys.argv[3],n,data)

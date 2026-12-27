"""Certify every root k=28..1099, 3 not dividing k. Generate any root >=28.

python3 effective.py                certify the finite part of the proof
python3 effective.py 29 board.csv   generate coordinates and verify exactly
python3 effective.py 1100           check one column plan without coordinates

Use Python 3.10+ with assertions. Distinct modular signatures suffice. Every
inversion modulo P is checked and no primality assumption is needed.
"""
import csv
import sys
from schedule import groups, labels
from hexagons import column, lattice, bounds, order
from check_board import verify

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")
from functools import lru_cache
from fractions import Fraction as F
from hexagons import SEED
from ring import ring
P=(1<<61)-1
def red(x):return x.numerator*pow(x.denominator,-1,P)%P
@lru_cache(None)
def family(m):
    if m==1: return [(1,1)]
    if m in [24,25]:
        S=[p[2] for p in SEED] if m==24 else [F(1,25)]+[F(24,25)*p[3] for p in SEED]
        return [(red(x),red(1/x)) for x in S]
    v=pow(m,-1,P)
    f=1-v
    g=pow(f,-1,P)
    return [(v,m),(f%P,g)]+[(f*w%P,g*iw%P) for w,iw in family(m-2)]
def options(w,h,swap=True):
    q=w*h//3
    for a in [0]+list(range(24,(q+1)//2))+[1]+list(range(-24,-(q//2),-1)):
        labels=(q,) if not a else ((a,q-a) if a>0 else (1,-a,q+a-1))
        for H in ([h,w] if swap else [h]):
            r=3*pow(H,-1,P)
            ss={(H*x+r*ix)%P for s in labels for x,ix in family(s)}
            if len(ss)==q:
                yield (H,labels),ss
def solve(k):
    seen=set()
    plans=[]
    for w,h,_ in ring(k):
        for c,s in options(w,h):
            if seen.isdisjoint(s):
                seen.update(s)
                plans.append(c)
                break
        else:return False,len(plans)
    assert len(seen)==k*k-1
    return True,plans

# Rows in cyclic A,B,C,D order, each containing a height followed by labels.
SPECIAL={
28:[(12,52),(12,64),(16,80),(13,24,41),
    (13,52),(16,25,39),(15,27,53),(13,28,37),
    (12,24,28),(16,26,38),(15,30,50),(13,29,36)],
29:[(14,26,30),(15,55),(14,84),(15,85),
    (15,70),(15,28,42),(14,33,37),(15,1,34,35),
    (15,24,31),(18,25,59),(17,24,61),(12,27,29)]
}

def parents(k):
    assert k>=28 and k%3
    a=(k-1)//2 if k%2 else (k-4)//2
    v=(11,14,14) if k==29 else (a,a,a)
    u=((1,0),(-1,1),(0,-1))
    for i in range(3):
        j,t=(i+1)%3,(i+2)%3
        a,d=v[i],v[j]
        b,e=k-1-a,k-1-d
        # Subtract the omitted coordinate from both entries since sum(u)=0.
        for x,y,z,w,h in ((0,0,k,a+1,d),(0,d,v[t]+1,a,e+1),
                          (a,d+1,0,b+1,e),(a+1,0,v[t],b,d+1)):
            assert w*h%3==0
            yield (x-z,y-z,u[i],u[j],w,h)

def choose(k):
    if k in SPECIAL:
        return [(h,row) for h,*row in SPECIAL[k]]
    if k<196:
        ok,rows=solve(k)
        assert ok
        return rows
    plans=[None]*12
    for h,q,p,K in groups(k):
        where=[i for i,(*_,w,z) in enumerate(parents(k)) if h in (w,z) and w*z==3*q]
        assert len(where)==p
        rows=list(labels(q,p,K))
        assert len(rows)==p
        flat=sum(rows,[])
        assert len(set(flat))==p*K and min(flat)>=25
        assert max(flat)-min(flat)<=48 and all(m%2 for m in flat)
        for index,row in zip(where,rows):
            assert plans[index] is None
            plans[index]=(h,row)
    return plans

def plan(k):
    rows=choose(k)
    assert len(rows)==12
    for (*_,w,z),(h,row) in zip(parents(k),rows):
        assert h in (w,z) and 3*sum(row)==w*z
        assert all(m==1 or m>=24 for m in row)
    assert sum(sum(row) for h,row in rows)==k*k-1
    return rows

def generate(k,path):
    r=-3 if k==29 else 0
    coords=[(r-1,r+1,-1,1,-r-1,-r+1)]
    for (a,b,u,v,w,z),(h,row) in zip(parents(k),plan(k)):
        def point(x,y):
            if h!=z:x,y=y,x
            return tuple((a+x)*U+(b+y)*V for U,V in zip(u,v))
        left=F(0)
        for m in row:
            side=F(3*m,h)
            for x,y,l,t in column(left,F(0),side,F(h),m):
                coords.append(bounds([point(x+i,y+j) for i in (0,l) for j in (0,t)]))
            left+=side
        assert left*h==w*z
    scale,data=lattice(coords)
    result=verify(k*k,scale*k,data)
    assert result[6]==1 and result['para']==k*k-1
    with open(path,'w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('hexagon_pieces side_N piece a1 b1 a2 b2 a3 b3'.split())
        for index,box in data.items():wr.writerow([k*k,scale*k,index,*box])
    print("Certified coordinates:",k*k,"pieces,",len(str(scale*k)),"digits in side.")

def prove(roots):
    seed=sorted(x[2] for x in SEED)
    assert min(seed)==F(1,21) and max(seed)==F(55,63)
    assert max(x/y for x,y in zip(seed,seed[1:]))==F(384,385)
    assert all(0<=order(1/(25*w))<=8 for w in seed)
    # Recheck by a different calculation using Section 4.
    cases=[(k,plan(k)) for k in roots]
    family.cache_clear()
    M=max(m for k,rows in cases for h,row in rows for m in row)
    G,I=[1],[1]
    for j in range(1,M+1):
        G.append(j*I[-1]%P)
        I.append(pow(j,-1,P)*G[-2]%P)
        assert I[-1]*G[-1]%P==1
    count=0
    for k,rows in cases:
        seen=set()
        for h,row in rows:
            for m in row:
                if m==1:
                    seen.add((h+3*pow(h,-1,P))%P)
                    continue
                a=3*pow(h,-1,P)*G[m]%P
                b=h*I[m]%P
                # X and Y strips, then the 24 rectangles in the core.
                seen.update((a*G[t]+b*I[t])%P for t in range(m-1,23,-2))
                seen.update((a*I[t]+b*G[t])%P for t in range(m-2,23,-2))
                C=G[24] if m%2 else G[23]
                for w in (seed if m%2 else [r[3] for r in SEED]):
                    c=C*red(w)%P
                    seen.add((a*c+b*pow(c,-1,P))%P)
        assert len(seen)==k*k-1,(k,len(seen))
        count+=len(seen)
        if k%100==1:print("Through root",k,flush=True)
    print("PASS:",len(cases),"roots,",count,"parallelograms. Modulus",P)

if __name__=='__main__':
    sys.setrecursionlimit(10000)
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    if len(sys.argv)==3:generate(int(sys.argv[1]),sys.argv[2])
    elif len(sys.argv)==2:prove([int(sys.argv[1])])
    else:prove(k for k in range(28,1100) if k%3)

"""Independent finite checks of specific failure modes. Run with python3 and assertions enabled."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from math import gcd
if not __debug__:raise SystemExit("Assertions required")
def v(x,y): return (x,x+y,y,-x,-x-y,-y)
def polygon(t):
    # Use all 15 pairs of support lines, including possibly redundant ones.
    cs=list(zip(v(1,0),v(0,1),t))
    pts=set()
    for (a,b,h),(c,d,k) in combinations(cs,2):
        D=a*d-b*c
        if not D:continue
        assert abs(D)==1
        x,y=(h*d-b*k)//D,(k*a-h*c)//D
        if all(s<=r for s,r in zip(v(x,y),t)):pts.add((x,y))
    if len(pts)<3:return None
    # Any feasible intersection of independent tight constraints is extreme.
    lens=[]
    for a,b,h in cs:
        pairs=[(x,y) for x,y in pts if a*x+b*y==h]
        assert len(pairs)<=2
        if len(pairs)<2:lens.append(0)
        else:
            (x,y),(r,s)=pairs
            lens.append(gcd(r-x,s-y))
    return tuple(lens)
def clipcheck(L):
    # Boundary cuts can touch only one direction or an adjacent pair.
    # Include every integer pair of relative cut levels in these ranges.
    r=L//3
    counts=Counter()
    U=range(r+1)
    masks=range(-L-r,L+r+1)
    seen=set()
    for g in U:
        for w in product(U,repeat=6):
            h=tuple(L+g-k for k in w)
            if h in seen:continue
            seen.add(h)
            raw=polygon(h)
            assert min(raw)>=L-2*r
            assert raw==tuple(h[i-1]+h[(i+1)%6]-h[i] for i in range(6))
            for s,t in product(masks,repeat=2):
                out=polygon((min(s,h[0]),min(t,h[1]))+h[2:])
                cnt=sum(x!=0 for x in out) if out else 0
                assert cnt==0 or cnt>=4,(h,s,t,out)
                counts[cnt]+=1
    print('L',L,'distinct support sextuples',len(seen),'histogram by remaining edges',dict(sorted(counts.items())),'total',sum(counts.values()))
clipcheck(3)
# Counterexample to unqualified uniqueness of equal areas in the close-pair sentence.
q=1092;n=q**3;L=52*q;m=n//L;r=L//3
assert m==22932 and n==m*L and n>=2**30
for j in [-2,-5]:
    assert (m+1-j)%3==0 and max(v(m+1,j))==m+1
    # A left neighbor of weight r enforces x >= n+r-g >= n.
    for g in range(r+1):assert (m+1)*L-(L+g-r)>=n
assert (0,3)==(1-1,1+2)
print('Two empty clipped cells can have equal area for every central weight. Positive-area qualifier required.')
# Exact worst-case estimates for the local lemma.
i=F(3,52*1024);j=F(9,52**3)
s=18*i+84*j+24*j*j
assert s<F(64,10000) and 76*s<F(1,2)
assert 6*F(4,3)**2*53**2<30000
print('Incident bound',s,float(s),'neighborhood',76*s,float(76*s),'area factor',6*F(4,3)**2*53**2)
# Independent test of the support-pinning injection. For fixed center weight
# and two pinned raw directions, each oriented translation class can use
# only one value per remaining active neighbor. Include all clipping patterns.
def injection_test(L):
    r=L//3;U=range(r+1); masks=range(-L-r,L+r+1);total=0
    for g,s,t in product(U,masks,masks):
        B={}
        for w in product(U,repeat=6):
            h=tuple(L+g-k for k in w)
            word=polygon((min(s,h[0]),min(t,h[1]))+h[2:])
            if not word:continue
            act=[i for i,ell in enumerate(word) if ell]
            pins=[i for i in act if i<2]
            for i in act:
                if len(pins)==2:break
                if all((i-a)%3 for a in pins):pins.append(i)
            assert len(pins)==2
            key=word,tuple(w[i] for i in pins)
            rest=tuple(w[i] for i in act if i not in pins)
            assert B.setdefault(key,rest)==rest
            total+=1
    print('L',L,'oriented positive cells with forced values checked',total)
injection_test(3)
injection_test(6)

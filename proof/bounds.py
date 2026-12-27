"""Exact numerical checks and D6 cases of the boundary-aligned argument."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from aligned import B,D,radius
if not __debug__:raise SystemExit('Assertions required')
T=700; a=F(799,100)
assert 24/(1-F(72,T*T))<F(49,2) and 8*T-1>=a*T
P=18/(a*T)+4/(24*a**2)+24/(24**2*a**4)
assert P<F(584,100000) and 76*P<F(1,2)
assert F(88,9)*F(49,2)**2<6000 and 8*T<6000
print('P',P,float(P),'76P',float(76*P),'defect coefficient',F(88,9)*F(49,2)**2)
def vec(i,j):return i,i+j,j,-i,-i-j,-j
def audit(m):
    cnt=Counter()
    for i in range(-m-1,m+2):
        for j in range(max(-m-1,-m-1-i),min(m+1,m+1-i)+1):
            if (i-j)%3:continue
            p=i,j
            f=vec(i,j)
            qs=[(i+x,j+y) for x,y in D]
            for d,q in enumerate(qs):assert B(q)-B(p)==1+f[d]
            if max(f)>m:
                for d in range(6):
                    if f[d]>m:assert radius(qs[(d+3)%6])<=m
                continue
            ons=[d for d in range(6) if f[d]==m]
            ext=[d for d,q in enumerate(qs) if radius(q)>m]
            if not ons:
                assert f.count(m-1)<=1 and ext==[d for d in range(6) if f[d]==m-1]
            else:
                assert len(ons)<=2
                assert sorted(set(h%6 for d in ons for h in (d-1,d,d+1)))==ext
            cnt[len(ons)]+=1
    assert cnt==Counter({0:m*m-m+1,1:2*m-6,2:6})
for m in range(3,124,3):audit(m)
print('All site counts, caps, exterior neighbors and lattice phases passed for m = 3,6,...,123')
# Normalize L=3. The parameter endpoints suffice to stress every affine active-edge inequality.
def lens(t):return [t[i-1]+t[(i+1)%6]-t[i] for i in range(6)]
for g,*q in product([0,1],repeat=7):
    h=[3+g-x for x in q]
    for row in (h,[3]+h[1:]):
        assert min(lens(row))>=1
    a,b,c=h[2:5]
    assert b>=2 and a+c-b>=1
    z=[0,a,a,b,c,c]
    assert lens(z)==[a+c,0,b,a+c-b,b,0]
    z=[0,0,b,b,c,c]
    assert lens(z)==[c,b,0,c,b,0]
print('Facets of the aligned interior, near-boundary, boundary and corner cells passed')

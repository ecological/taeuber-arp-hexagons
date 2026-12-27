"""Exact finite portions of the all-counts proof, Python 3.9+.

Run python3 all_counts.py in the directory containing seed24.csv.
The seed file is the perfect/solution24.csv of platers and contributors.
The four-box construction is based on CazzoKenny's Studies 03 and 07.
Read all_counts.md for the geometry, infinite proof, and attribution.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import csv

if not __debug__:
    raise RuntimeError("Run without -O or PYTHONOPTIMIZE, which disable assertions.")


def seed():
    with Path(__file__).with_name("seed24.csv").open() as fp:
        tiles = [tuple(map(int,row[1:])) for row in list(csv.reader(fp))[1:]]
    D = 4435200
    assert len(tiles) == 24
    for x,y,w,h in tiles:
        assert 0 <= x < x+w <= D and 0 <= y < y+h <= D and 24*w*h == D*D
    for (x,y,w,h),(u,v,a,b) in combinations(tiles,2):
        assert x+w <= u or u+a <= x or y+h <= v or v+b <= y
    widths = [F(w,D) for x,y,w,h in tiles]
    heights = [F(h,D) for x,y,w,h in tiles]
    assert len(set(widths)) == len(set(heights)) == 24
    assert max(widths+heights) == F(7,8)
    assert max(a/b for a,b in combinations(sorted(widths),2)) == F(384,385)
    assert all(max(x.numerator,x.denominator) <= 2**23 for x in widths+heights)
    def v(n):
        return (n & -n).bit_length()-1
    assert all(abs(v(x.numerator)-v(x.denominator)) <= 8 for x in widths+heights)
    return widths,heights


def small_case(N,template):
    m = (N-1)//3
    r = N-3*m
    p = 2 if r==3 else 1
    assert 1 <= r <= 3 and 24 <= m < 512
    A = F(3,N)
    c = F(1,50) if N==75 else F(r,N)
    W,S = 1-c,1+c
    if N==75:
        p = 1
    t = (p*A+c*c/2)/S
    B = S-t
    assert 0 < c < t < 1 and c < B < 1
    # Each box has local width, height, weight, horizontal-first flag, clip, transpose.
    if N==75:
        d = F(1,5)
        assert d*d == A
        boxes = [(F(1),W,24,True,d,False),(F(1),W,24,False,d,False),
                 (S,t,1,False,c,False),(S,B,25,False,c,False)]
        lengths = [d]  # The extra rhombus made from the two clipped corners.
    else:
        flip_u = N in {76,77,78,80,99,108,135,385,528,770,1155}
        flip_v = N in {76,77,78}
        boxes = [(F(1),W,m,True,F(0),flip_u),(F(1),W,m,False,F(0),flip_v),
                 (S,t,p,False,c,False),(S,B,m+r-p,r==1,c,False)]
        lengths = []
    pentagons = []
    for x,y,k,hor,d,flip in boxes:
        assert min(x,y)>d and x*y-d*d/2 == k*A
        for _ in range(k-(1 if d else 24)):
            if hor:
                lengths.append(x)
                y -= A/x
            else:
                lengths.append(y)
                x -= A/y
            assert min(x,y)>d
            hor = not hor
        if d:
            assert x*y-d*d/2 == A
            pentagons.append(max(x,y))
        else:
            assert x*y == 24*A
            lengths.extend((x if hor else y)*q for q in template[int(flip)])
    assert len(set(pentagons)) == len(pentagons) == (4 if N==75 else 2)
    assert len(lengths)+len(pentagons) == N
    assert len({min(x,A/x) for x in lengths}) == len(lengths), N


# Exact polynomial operations in ascending degree for the shift X = m - 512.
def add(a,b):
    return tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i in range(max(len(a),len(b))))


def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return tuple(c)


def asr(x):
    return x if isinstance(x,R) else R((x,))


class R:
    """A rational function with integral numerator and denominator."""
    def __init__(self,n,d=(1,)):
        self.n,self.d = n,d
    def __mul__(self,b):
        b = asr(b)
        return R(mul(self.n,b.n),mul(self.d,b.d))
    __rmul__ = __mul__
    def __add__(self,b):
        b = asr(b)
        return R(add(mul(self.n,b.d),mul(self.d,b.n)),mul(self.d,b.d))
    __radd__ = __add__
    def __neg__(self):
        return R(tuple(-x for x in self.n),self.d)
    def __sub__(self,b):
        return self+(-asr(b))
    def __rsub__(self,b):
        return b+(-self)
    def __truediv__(self,b):
        b = asr(b)
        return self*R(b.d,b.n)
    def __rtruediv__(self,b):
        return asr(b)/self


def short_products():
    checks = 0
    def verify(q,label):
        nonlocal checks
        checks += 1
        assert q.n[0] != 0 and all(x*q.n[0] >= 0 for x in q.n), label
        assert q.d[0] > 0 and min(q.d) >= 0, label
    for r in (1,2,3):
        m = R((512,1))
        N = 3*m+r
        S = (N+r)/N
        W = 3*m/N
        # At depth L use index j=m+shift-L for E and m-L for u.
        shift = 0 if r==1 else 2
        g = [S]
        u = [R((1,))]
        for L in range(70):
            j = m+shift-L
            g.append(((6*N*(j-1)+r*r)/(2*N*N))/g[-1])
            u.append((m-L-1)/m/u[-1])
        for L in range(64):
            for h in (1,3,5):
                verify(g[L]-g[L+h],(r,L,"g-g",h))
            for relative in range(-5,6):
                depth = L-shift-relative
                if depth>=0:
                    verify(g[L]-u[depth],(r,L,"g-u",relative))
                    verify(g[L]-W*u[depth],(r,L,"g-v",relative))
        # Redundant check of the arm-only inequality near the top.
        for depth in range(65):
            verify(u[depth+1]-W*u[depth],(r,depth,"u-v"))
    assert checks == 4853
    return checks


if __name__=="__main__":
    wh = seed()
    print("24-tile seed and bounds verified.",flush=True)
    for N in range(73,1537):
        small_case(N,wh)
    print("All 1,464 counts from 73 through 1,536 passed.",flush=True)
    print(f"All {short_products():,} polynomial sign checks passed.")

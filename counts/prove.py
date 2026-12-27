"""Finite checks for the main proof. Uses only exact integers and rationals."""
import sys
from fractions import Fraction as F
from itertools import combinations
from hexagons import SEED, order, plans, geometry, board
from check_board import verify

if not __debug__:
    raise RuntimeError('Do not disable assertions')


def seed_checks():
    assert len(SEED)==24
    for x,y,w,h in SEED:
        assert 0<=x<x+w<=1 and 0<=y<y+h<=1 and w*h==F(1,24)
        assert F(1,24)<w<1
    for (x,y,w,h),(u,v,a,b) in combinations(SEED,2):
        assert x+w<=u or u+a<=x or y+h<=v or v+b<=y
    w,h = zip(*[(w,h) for x,y,w,h in SEED])
    assert len(set(w))==24
    L = {1:[F(1)],24:list(w)}
    for t in range(25,40):
        w,h = [F(1,t)]+[F(t-1,t)*y for y in h],[F(1)]+list(w)
        L[t] = w
    def ratio(xs):
        a=sorted(xs)
        return max(x/y for x,y in zip(a,a[1:]))
    core=L[25]
    assert min(core)==F(1,25) and max(core)==F(21,25)
    assert min(map(order,core))>=0 and ratio(core)==F(384,385)
    fixed=sum((L[i] for i in (27,29,31,35)),[])
    assert ratio(fixed)==F(1088,1089)
    fixed += L[37]+L[39]
    assert len(set(fixed))==len(fixed) and max(map(order,fixed))<=21
    assert min(fixed)==F(1,39) and max(fixed)==F(38,39)
    print('Seed, core, small-label ratios and valuations passed.')
    return {k:L[k] for k in (1,24,25)}


def check_prefix():
    for n in range(73,153):
        side,tiles = board(n)
        verify(n,side,tiles)
    print('80 integer boards, n = 73 through 152, passed.')


def check_columns(L,P):
    # Compare h*w + A/(h*w) in Z/PZ. All inversions are checked by pow.
    # A collision over Q would force a collision modulo P.
    def reduce(x):
        return x.numerator*pow(x.denominator,-1,P)%P
    def pair(x):
        z=reduce(x)
        return z,pow(z,-1,P)
    M={j:list(map(pair,lst)) for j,lst in L.items()}
    total=0
    for m in range(26,3000):
        z=pow(m,-1,P)
        f=(1-z)%P
        g=pow(f,-1,P)
        M[m]=[(z,m),(f,g)]+[(f*x%P,g*y%P) for x,y in M[m-2]]
        if m>=240:
            del M[m-135]
        if m<51:
            continue
        for n in range(3*m,3*m+3):
            A,c,S,t,B,K,D,h=geometry(n)
            if c:
                assert S*t-c*c/2==A==(S-D)*B-c*c/2
            seen=set()
            plan=plans(n)
            assert len(plan)==3
            for (height,labels),weight,desired in zip(plan,(m,m,K),(1,1,h)):
                assert sum(labels)==weight and height==desired
                v=reduce(height)
                p=reduce(A)*pow(v,-1,P)%P
                for j in labels:
                    assert len(M[j])==j
                    seen.update((v*w+p*inv)%P for w,inv in M[j])
            assert len(seen)==2*m+K, ('collision',n)
            total += len(seen)
    print('8,847 plans, n = 153 through 8,999, passed.', total, 'parallelograms. Modulus',P)


if __name__=='__main__':
    L=seed_checks()
    check_prefix()
    check_columns(L,int(sys.argv[1]) if len(sys.argv)>1 else 2**61-1)

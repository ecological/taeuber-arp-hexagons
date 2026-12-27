"""Exact witnesses for all integer counts n >= 73. Python 3.10+, standard library.
See the research note for proof, provenance, orientation and scale conventions.
The 24-template is from platers and contributors. See SEED-LICENSE.txt.
"""
import csv
import sys
from fractions import Fraction as F
from math import lcm
from pathlib import Path
from interval_boards import read_seed, board as small_board

SEED = read_seed(Path(__file__).with_name('seed24.csv'))


def order(q):
    def v(a):
        return (a & -a).bit_length()-1
    assert q > 0
    return v(q.numerator)-v(q.denominator)


def geometry(n):
    m,r = divmod(n,3)
    A = F(3,n)
    c = F(r,n)
    S = 1+c
    t = (A+c*c/2)/S if r else F(0)
    B = S-t
    K = m+r-2 if r else m
    D = K*A/B
    h = B if order(B)>0 else D
    if r:
        assert 0<c<t<1 and c<S-D<1 and c<B and 1-F(1,m)<min(B,D)<=max(B,D)<1
        assert order(h)>0
    return A,c,S,t,B,K,D,h


def plans(n):
    """For n>=153. Entries are height and ordered column weights."""
    m,r = divmod(n,3)
    if m<51:
        raise ValueError("Use small_board for n<153")
    *_,K,D,h = geometry(n)
    if m<117:
        if r:
            return [(1,(m,)),(1,(24,m-24)),(h,(K,))]
        if m in (54,63,112):
            a,b = 25,26
        elif m in (55,56,64,66,70,72,75,80,84,88,90,96,100,105):
            a,b = 24,26
        elif m==60:
            a,b = 24,27
        else:
            a,b = 24,25
        return [(1,(m,)),(1,(a,m-a)),(1,(b,m-b))]
    if r:
        u,v = ((27,35),(29,31)) if m%2 else ((29,),(27,))
        fixed = (u,v,u if r==2 else v+(1,))
        shift = m in (412,445)
    else:
        fixed = ((29,39),(31,35),(27,37)) if m%2 else ((31,),(29,),(27,))
        shift = m in (412,414,449,451) or (m%2 and 781<=m<=1521)
    out = []
    for s,q,height in zip(fixed,(m,m,K),(1,1,h)):
        s = tuple(x+20 if shift and x!=1 else x for x in s)
        out.append((height,s+(q-sum(s),)))
    return out


def column(x,y,w,h,j):
    """Transposed copy of T_j mapped to the specified rectangle."""
    if j==1:
        yield x,y,w,h
        return
    assert j>=24
    transpose = True
    while j>24:
        if transpose:
            dh = h/j
            h -= dh
            yield x,y+h,w,dh
        else:
            dw = w/j
            w -= dw
            yield x+w,y,dw,h
        transpose = not transpose
        j -= 1
    for u,v,a,b in SEED:
        if transpose:
            u,v,a,b = v,u,b,a
        yield x+u*w,y+v*h,w*a,h*b


def bounds(points):
    axes = zip(*((x,y,-x-y) for x,y in points))
    return tuple(t for vals in axes for t in (min(vals),max(vals)))


def lattice(rows):
    scale = lcm(*(x.denominator for row in rows for x in row))
    return scale,{i:tuple(x.numerator*(scale//x.denominator) for x in row)
                  for i,row in enumerate(rows,1)}


def board(n):
    if n<73:
        raise ValueError('n must be at least 73')
    if n<153:
        return small_board(n,SEED)
    A,c,S,t,B,K,D,h = geometry(n)
    rows = []
    def add(place,x,y,w,z,d=0):
        assert w*z-d*d*F(1,2)==A and min(w,z)>d>=0
        rows.append(bounds(place(u,v) for u,v in
                          ((x,y),(x+w,y),(x+w,y+z-d),(x+w-d,y+z),(x,y+z))))
    def U(x,y): return x+y+c-1,1-x
    def V(x,y): return y+c,x-1
    def C(x,y): return c-x,x+y-t
    def E(x,y): return x-1,B-x-y
    if c:
        add(C,0,0,S,t,c)
        add(E,D,0,S-D,B,c)
    for (f,w,b),(height,labels) in zip(((U,1,1-c),(V,1,1-c),(E,D,B)),plans(n)):
        assert height==w or height==b
        length = w if height==b else b
        def place(x,y):
            return f(x,y) if height==b else f(y,x)
        x = F(0)
        for j in labels:
            size = j*A/height
            for rect in column(x,F(0),size,F(height),j):
                add(place,*rect)
            x += size
        assert x==length
    assert len(rows)==n
    return lattice(rows)


def write(n,out):
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)  # Exact output may be very large.
    scale,tiles = board(n)
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow('hexagon_pieces side_N piece a1 b1 a2 b2 a3 b3'.split())
    for i,t in tiles.items():
        writer.writerow([n,scale,i,*t])


if __name__=='__main__':
    write(int(sys.argv[1]),sys.stdout)

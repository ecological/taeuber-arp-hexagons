"""Generate integer witnesses for every piece count 73 through 153.

This is an independent implementation of two constructions by CazzoKenny.
At 75 use Study 03, sections 2-3, with N=5, divided by 5.
For other counts the four region maps and alternating strips follow
Study 07, sections 2 and 4. Its theorem assumes gcd(count,6)=1.
We check the even and multiple-of-three extensions by direct certificates.
https://github.com/cazzokenny/Sophie-Taeuber-Arp-Problem/blob/952d5c1/research/papers/03.pdf
https://github.com/cazzokenny/Sophie-Taeuber-Arp-Problem/blob/952d5c1/research/papers/07.pdf

For multiples of three from 78 on, write n=3m+3 and give the small
clipped region C two tiles. Cut off a strip of width A/t from the left.
Transpose the 24-tile templates at the counts listed in the code.

seed24.csv is from Victor Tao (platers) and contributors, under the MIT
license in SEED-LICENSE.txt.
https://github.com/platers/mondrian-problem/blob/9d2c7c6/perfect/solution24.csv

Run python3 interval_boards.py > interval_boards.csv
The seed file is expected next to this script, or supply its path as argument.
Coordinates in the output are x, y, -x-y. A denotes area in axial coordinates,
which is half the number of elementary triangles at integer scale.
"""
import csv
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import sys

COUNTS = tuple(range(73,154))

def read_seed(path):
    with open(path, newline="") as f:
        rows = list(csv.reader(f))[1:]
    return [tuple(F(int(v), 4435200) for v in row[1:]) for row in rows]

def board(n, seed):
    if n not in COUNTS:
        raise ValueError("Expected a piece count from 73 through 153")
    m = (n-1)//3
    r = n-3*m
    A = F(3, n)
    c = F(1,50) if n==75 else F(r, n)
    W, S = 1-c, 1+c
    p = 2 if r==3 and n!=75 else 1
    t = (p*A+c*c/2)/S
    B = S-t
    regions = []

    def add(place, x, y, w, h, clip=F(0)):
        if not (0 <= clip < min(w,h) and w*h-clip*clip/2 == A):
            raise ValueError("Invalid area or clipped corner")
        pts = [(x,y), (x+w,y), (x+w,y+h-clip), (x+w-clip,y+h), (x,y+h)]
        coords = [place(u,v) for u,v in pts]
        columns = ([u for u,v in coords], [v for u,v in coords], [-u-v for u,v in coords])
        regions.append(tuple(a for col in columns for a in (min(col),max(col))))

    def strip_box(place, w, h, k, horizontal, clip=0, transpose=False):
        # Remove strips from the bottom and left alternately. In the clipped
        # rectangle the missing triangle stays at the top right throughout.
        x = y = F(0)
        stop = 1 if clip else 24
        for _ in range(k-stop):
            if horizontal:
                d = A/w
                add(place,x,y,w,d)
                y += d
                h -= d
            else:
                d = A/h
                add(place,x,y,d,h)
                x += d
                w -= d
            horizontal = not horizontal
        if clip:
            add(place,x,y,w,h,clip)
        else:
            for u,v,a,b in seed:
                if horizontal == transpose:
                    u,v,a,b = v,u,b,a
                add(place,x+w*u,y+h*v,w*a,h*b)

    def U(X,Y): return X+Y+c-1,1-X
    def V(X,Y): return Y+c,X-1
    def C(X,Y): return c-X,X+Y-t
    def E(X,Y): return X-1,B-X-Y
    if n==75:
        # Here U and V lose opposite halves of the last rhombus.
        strip_box(U,1,W,24,True,clip=F(1,5))
        strip_box(V,1,W,24,False,clip=F(1,5))
        add(C,0,0,S,t,c)
        strip_box(E,S,B,25,False,clip=c)
        add(lambda X,Y:(F(4,5)+X,Y-X),0,0,F(1,5),F(1,5))
    else:
        strip_box(U,1,W,m,True,transpose=n in (76,77,78,80,99,108,135))
        strip_box(V,1,W,m,False,transpose=n in (76,77,78))
        strip_box(C,S,t,p,False,clip=c)
        strip_box(E,S,B,m+r-p,r==1,clip=c)
    if len(regions) != n:
        raise ValueError("Incorrect number of pieces")
    side = lcm(*(v.denominator for row in regions for v in row))
    return side, {i:tuple(int(v*side) for v in row) for i,row in enumerate(regions, 1)}

def write(seed, out):
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow("hexagon_pieces side_N piece a1 b1 a2 b2 a3 b3".split())
    for n in COUNTS:
        side, tiles = board(n,seed)
        for i,bounds in tiles.items():
            writer.writerow([n,side,i,*bounds])

if __name__ == "__main__":
    seedfile = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("seed24.csv")
    write(read_seed(seedfile), sys.stdout)

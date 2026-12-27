"""Construct and audit a perfect 143-piece nonregular lattice hexagon.
Side sequence 1,2,3,1,2,3 before clearing denominators. The outer polygon
has vertices (0,0), (1,0), (1,2), (-2,5), (-3,5), (-3,3).
"""
import csv
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from hexagons import column, bounds, lattice
from check_board import boundary,cross,hull,intrinsic,overlap,require


def construct():
    # Start with a 1 by 2 box, then sweep the left and top sides by (-3,3).
    rows = []
    for w,h,f in [(1,2,lambda x,y:(x,y)),
                  (3,1,lambda x,y:(y-x,2+x)),
                  (2,3,lambda x,y:(-y,x+y))]:
        for x,y,s,t in column(F(0),F(0),F(w),F(h),13*w*h):
            rows.append(bounds([f(x,y),f(x+s,y),f(x+s,y+t),f(x,y+t)]))
    return lattice(rows)


def audit(scale,tiles):
    outer=((-3*scale,scale),(0,5*scale),(-3*scale,0))
    jumps=Counter()
    boundary(hull(outer),-1,jumps)
    require(len(tiles)==143,'count')
    shapes=set()
    boxes=[]
    for row in tiles.values():
        box=tuple(zip(row[::2],row[1::2]))
        require(all(l<=a<b<=h for (a,b),(l,h) in zip(box,outer)),'bounds')
        boxes.append(box)
        p=hull(box)
        boundary(p,1,jumps)
        require(len(p)==4 and all(a+c==b+d for a,b,c,d in zip(*p)),'shape')
        require(13*cross(*p[:3])==scale*scale,'area')
        shapes.add(intrinsic(p))
    require(not any(jumps.values()),'boundary')
    require(len(shapes)==143,'congruence')
    require(not any(overlap(a,b) for a,b in combinations(boxes,2)),'overlap')


if __name__=='__main__':
    import sys
    scale,tiles=construct()
    audit(scale,tiles)
    if len(sys.argv)>1:
        with open(sys.argv[1],'w') as fh:
            writer=csv.writer(fh,lineterminator='\n')
            writer.writerow('count scale piece a1 b1 a2 b2 a3 b3'.split())
            for i,row in tiles.items():
                writer.writerow((143,scale,i,*row))
    print('PASS 143 distinct equal-area parallelograms in the 1,2,3 hexagon.')

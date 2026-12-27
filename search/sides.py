"""Exact short-straight-gap obstructions for side 48, by candidate classes."""
from math import isqrt
from collections import defaultdict

def classes(A):
    # A tile with acute left end and bottom side w has X=w, c=0.
    # Then A = 2wh - d^2. Right end is acute iff d=h.
    out=defaultdict(set)
    for w in range(1,97):
        for h in range(1,97):
            if 2*w*h<A:continue
            d=isqrt(2*w*h-A)
            if d*d!=2*w*h-A or d>min(w,h):continue
            s=w+h-d
            if s>96 or w+h>144:continue
            key=(min(w,h),max(w,h),d)
            out[key].add((w,int(h==d)))
    return dict(out)

def allowed(A, removed=()):
    shapes=classes(A)
    # state a denotes number of AA-sided tiles used, truncated to 1.
    # The remaining tiles are singly acute. Sumset uses every class at most once.
    B=[1,0]
    for key,edges in shapes.items():
        if key in removed:continue
        nb=B.copy()
        for w,aa in edges:
            for a in range(2-aa):
                nb[aa+a] |= B[a]<<w
        B=nb
    return B

def lengths(bits,m):
    return [j for j in range(1,m) if (bits>>j)&1]

for A in (432,576):
    shapes=classes(A)
    q=min(w for choices in shapes.values() for w,a in choices if a)
    print('Area',A)
    print('AA side and altitude',sorted((w,key[2]) for key,choices in shapes.items() for w,a in choices if a))
    print('AO lengths by class',sorted(sorted(w for w,a in S if not a) for S in shapes.values() if any(not a for _,a in S)))
    B=allowed(A)
    print('Forbidden AA lengths below',2*q, lengths(~B[1],2*q))
    print('Forbidden AO lengths below',q, lengths(~B[0],q))
    print('Allowed AA decompositions by central tile')
    for key,S in shapes.items():
        for w,aa in S:
            if aa and w<2*q:
                print('  width',w, 'altitude',key[2], lengths(allowed(A,[key])[0]<<w,2*q))
for A in (432,576):
    assert not any(2*(48+c)*h-c*c-(h-u)**2==A
                   for h in range(1,97) for c in range(1,min(48,h)+1)
                   for u in range(1,min(48,h)+1))
    print('No OO side of length 48 at area',A)

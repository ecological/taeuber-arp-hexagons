"""Independent integer validator. Checks multiplicity by oriented boundary cancellation.
Direct pairwise disjointness is additionally checked for small boards.
"""
import csv,sys
from collections import Counter
from itertools import combinations,product
def require(b, context):
    if not b: raise ValueError(context)

def read_csv(file):
    with open(file,encoding='utf8',newline='') as f:
        rows=csv.reader(x for x in f if not x.startswith('#'))
        require(next(rows)==['hexagon_pieces','side_N','piece','a1','b1','a2','b2','a3','b3'],'header')
        return [tuple(map(int,x)) for x in rows]

def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(box):
    # Intersect all pairs of support lines from different directions.
    points=set()
    for i,j in combinations(range(3),2):
        for a,b in product(box[i],box[j]):
            v=[0]*3
            v[i],v[j],v[3-i-j]=a,b,-a-b
            if all(l<=x<=h for x,(l,h) in zip(v,box)): points.add(tuple(v))
    require(len(points)>=3,'no polygon')
    require(tuple((min(col),max(col)) for col in zip(*points))==box,'loose bounds')
    def chain(seq):
        out=[]
        for v in seq:
            while len(out)>1 and cross(out[-2],out[-1],v)<=0: out.pop()
            out.append(v)
        return out
    q=sorted(points)
    P=chain(q)[:-1]+chain(reversed(q))[:-1]
    require(len(P)==len(points),'non-extreme point')
    return P

def intrinsic(P):
    # Each dot-product metric length squared equals half of the sum
    # of squares in three coordinates. Only the doubled value is needed.
    # Congruent polygons have identical multisets even after reflection.
    # Distinct multisets prove noncongruence. Equality would be inconclusive.
    return tuple(sorted(sum((x-y)**2 for x,y in zip(a,b)) for a,b in combinations(P,2)))

def boundary(P,sign,changes):
    # An edge contributes +1 or -1 over its coordinate interval. Store
    # only the jumps at its ends. Opposite traversals cancel at T junctions too.
    for a,b in zip(P,P[1:]+P[:1]):
        fixed=[i for i in range(3) if a[i]==b[i]]
        require(len(fixed)==1,'non-lattice edge')
        i=fixed[0]; j=(i+1)%3
        changes[i,a[i],a[j]]+=sign
        changes[i,a[i],b[j]]-=sign

def overlap(A,B):
    lo=[max(p[0],q[0]) for p,q in zip(A,B)]
    hi=[min(p[1],q[1]) for p,q in zip(A,B)]
    # The sum of 3 nonempty open intervals is an open interval.
    return all(l<h for l,h in zip(lo,hi)) and sum(lo)<0<sum(hi)

def verify(m,n,tiles,expected=None):
    require(n>0 and m>=2 and set(tiles)==set(range(1,m+1)),'tile IDs')
    sides=Counter(); signatures=set(); jumps=Counter(); boxes=[]
    boundary(hull(((-n,n),)*3),-1,jumps)
    for t,row in sorted(tiles.items()):
        require(len(row)==6 and all(-n<=x<=n for x in row),(m,t,'outside'))
        B=tuple(zip(row[::2],row[1::2])); boxes.append(B)
        P=hull(B); boundary(P,1,jumps)
        area=sum(cross(P[0],a,b) for a,b in zip(P[1:],P[2:]))
        require(m*area==6*n*n,(m,t,'area'))
        signatures.add(intrinsic(P))
        if len(P)==4 and all(a+c==b+d for a,b,c,d in zip(*P)): sides['para']+=1
        else: sides[len(P)]+=1
    require(len(signatures)==m,(m,'distance collision'))
    require(not any(jumps.values()),(m,'boundary mismatch'))
    if m<=500: require(not any(overlap(p,q) for p,q in combinations(boxes,2)),(m,'overlap'))
    kinds=(sides[3],sides['para'],sides[4],sides[5])
    if expected: require(kinds==expected,(m,kinds,expected))

    e=4 if m==75 else (2 if m<153 or m%3 else 0)
    if expected is None:
        require(kinds==(0,m-e,0,e) or (sides[6]==1 and sides['para']==m-1), (m,kinds))
    return sides

if __name__=='__main__':
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(0)
    data=read_csv(sys.argv[1])
    m,n= data[0][:2]
    require(len(data)==m and all(row[:2]==(m,n) for row in data),'single board required')
    print(m, verify(m,n,{row[2]:row[3:] for row in data}), 'PASS')

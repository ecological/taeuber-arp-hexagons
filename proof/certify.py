"""Independent integer validator. Checks multiplicity by oriented boundary cancellation.
Rebuild the actual polygons, check their areas and compare cyclic side words.
"""
import csv,sys
from collections import Counter
from itertools import combinations,product
def require(b, context):
    if not b: raise ValueError(context)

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

def boundary(P,sign,changes):
    # An edge contributes +1 or -1 over its coordinate interval. Store
    # only the jumps at its ends. Opposite traversals cancel at T junctions too.
    for a,b in zip(P,P[1:]+P[:1]):
        fixed=[i for i in range(3) if a[i]==b[i]]
        require(len(fixed)==1,'non-lattice edge')
        i=fixed[0]; j=(i+1)%3
        changes[i,a[i],a[j]]+=sign
        changes[i,a[i],b[j]]-=sign

def check(filename):
    jumps=Counter()
    seen=set()
    total=0
    smallest=10**100
    largest=0
    with open(filename) as file:
        reader=csv.reader(file)
        next(reader)
        for i,row in enumerate(reader,1):
            n,j,a,*s=map(int,row)
            if i==1:
                N=n
                boundary(hull(((-N,N),)*3),-1,jumps)
            require(n==N and j==i and len(s)==6 and all(abs(u)<=N for u in s),'input bounds')
            p=hull(tuple(zip(s[::2],s[1::2])))
            boundary(p,1,jumps)
            area=sum(cross(p[0],v,w) for v,w in zip(p[1:],p[2:]))
            require(a==area>0,'tile area')
            total+=area
            smallest=min(smallest,a)
            largest=max(largest,a)
            seq=[0]*6
            for v,w in zip(p,p[1:]+p[:1]):
                dx,dy,dz=[b-a for a,b in zip(v,w)]
                d=max(abs(dx),abs(dy),abs(dz))
                h=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)].index((dx//d,dy//d))
                seq[h]=d
            key=min(tuple(q[t:]+q[:t]) for q in (seq,seq[::-1]) for t in range(6))
            require(key not in seen,('repeated shape',i))
            seen.add(key)
    require(len(seen)>=2 and total==6*N*N and not any(jumps.values()),'bad cover')
    print('PASS',filename,'side',N,'tiles',len(seen),'areas',smallest,largest,'defect',largest-smallest)
if __name__=='__main__':
    for path in sys.argv[1:]: check(path)


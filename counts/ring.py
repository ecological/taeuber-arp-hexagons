"""Exact single-exception examples using the twelve-box ring.
The convenient finite search here is separate from the asymptotic proof.
"""
from fractions import Fraction as F
from hexagons import column, bounds, lattice
from check_board import verify

def ring(k):
    a,b = ((k-1)//2,)*2 if k%2 else ((k-4)//2,(k+2)//2)
    assert a+b+1==k and a>0 and k%3
    # Relative to the 120-degree pair u_i and u_{i+1}.
    basis = ((1,0),(-1,1),(0,-1),(1,0))
    for i in range(3):
        p,q = basis[i:i+2]
        for x,y,w,h in ((-k,-k,a+1,a),(-a-1,-1,a,b+1),(a,a+1,b+1,b),(1,-a,b,a+1)):
            # Swap axes to match the height choices of the proof.
            def place(s,t,x=x,y=y,p=p,q=q):
                return (x+s)*p[0]+(y+t)*q[0],(x+s)*p[1]+(y+t)*q[1]
            if k%2 and h!=a:
                yield h,w,lambda s,t,place=place:place(t,s)
            else:
                yield w,h,place

def find(k):
    rows=[(-1,1)*3]
    seen=set()
    schedules=[]
    for w,h,place in ring(k):
        m=w*h//3
        assert 3*m==w*h
        for labels in [(m,)]+[(x,m-x) for x in range(24,(m+1)//2)]:
            if min(labels)<24:
                continue
            x0=F(0)
            shapes=set()
            additions=[]
            for j in labels:
                size=F(3*j,h)
                for x,y,s,t in column(x0,F(0),size,F(h),j):
                    shapes.add(min(s,t))
                    additions.append(bounds([place(x,y),place(x+s,y),place(x+s,y+t),place(x,y+t)]))
                x0+=size
            if len(shapes)==m and shapes.isdisjoint(seen):
                assert x0==w
                seen.update(shapes)
                rows.extend(additions)
                schedules.append(labels)
                break
        else:
            return None
    assert len(rows)==k*k
    scale,tiles=lattice(rows)
    side=scale*k
    result=verify(k*k,side,tiles)
    assert result[6]==1 and result['para']==k*k-1
    return side,tiles,schedules

if __name__=='__main__':
    import sys,csv
    for k in ([int(sys.argv[1])] if len(sys.argv)>1 else [37,38,40,41]):
        result=find(k)
        if not result:
            raise ValueError('No example found by the short search at k='+str(k))
        side,tiles,schedules=result
        if len(sys.argv)>2:
            with open(sys.argv[2],'w') as f:
                writer=csv.writer(f,lineterminator='\n')
                writer.writerow('hexagon_pieces side_N piece a1 b1 a2 b2 a3 b3'.split())
                for idx,row in tiles.items():
                    writer.writerow((k*k,side,idx,*row))
        print('PASS k =',k,'n =',k*k,'side =',side,'columns =',schedules)

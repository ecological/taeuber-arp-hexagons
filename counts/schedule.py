"""Large-ring column groups. See the proof of Theorem 2. Indices start at zero."""

def groups(k):
    assert k%3
    a,b= ((k-1)//2,)*2 if k%2 else ((k-4)//2,(k+2)//2)
    if k%2:
        yield a, a*(a+1)//3,12,2
    else:
        ks=(8,6,4,3) if a%2 else (6,5,4,2)
        for h,w,K in zip((a,a+1,b,b+1),(a+1,b,b+1,a),ks):
            assert (h*w)%3==0
            yield h,h*w//3,3,K

def labels(q,p,K):
    assert (q-K)%2==0
    B,R=divmod((q-K)//2-K*(p*K-1)//2,K)
    assert K*(p*K-1)%2==0
    for i in range(p):
        def rank(j):
            if K%2 and j<3:
                return (i+j)%3
            return i if (j-K)%2==0 else p-1-i
        row=[2*(B+p*j+rank(j)+(j>=K-R))+1 for j in range(K)]
        assert sum(row)==q
        yield row


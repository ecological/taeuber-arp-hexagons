"""Check every start against independent shape and rank lists. Run inside search/."""
from pathlib import Path
from itertools import product
from math import isqrt
from collections import Counter
import csv
if not __debug__:raise SystemExit('Assertions required')
N=48
def canon(t):
    w,z,h,a,*_ = t
    return max((w,z,h,a),(a,h,z,w))
def score(q):
    w,z,h,a=q
    return int(w==z)+int(h==a) if a else 0
def ordinary(q):
    w,z,h,a=q
    return (-int(w>0 and z>w)-int(a>0 and h>a),-w-a,q)
def special(q):
    return ({1:0,2:1,0:2}[score(q)],-q[0]-q[3],q)
def word(t):
    # Six edge lengths, zero included for a missing direction.
    e=tuple(t[j-1]+t[(j+1)%6]-t[j] for j in range(6))
    assert min(e)>=0
    return min(u[j:]+u[:j] for j in range(6) for u in (e,e[::-1]))
def key(t):
    return tuple(sorted(t[i]+t[i+3] for i in range(3)))+(min(sum(t[0::2]),sum(t[1::2])),)
def roots(A):
    shapes={};corner=set()
    for X,h in product(range(1,97),repeat=2):
        for a in range(min(X-1,h)+1):
            c2=2*X*h-a*a-A
            if c2<0:continue
            c=isqrt(c2)
            if c*c!=c2 or c>min(X,h):continue
            w=X-a;z=w+h-c
            t=w,z,h,a,0,0
            if max(w,a)<=48 and z<=96:corner.add(canon(t))
            if z>96 or max(X+h-a,X+h-c)>144:continue
            shapes[t]=word(t)
    d={}
    for q,s in shapes.items():
        assert d.setdefault(key(q),s)==s
    assert len(d)==len(set(shapes.values()))
    counts=len(shapes),len(d),len(corner),sum(score(q)==1 for q in corner),sum(score(q)==2 for q in corner)
    assert counts=={432:(216,35,121,18,4),576:(287,42,159,23,5)}[A]
    assert all(q+(0,0) in shapes for q in corner)
    print(A,'templates, classes, starts, score 1, score 2:',counts)
    return sorted(corner,key=ordinary),sorted((q for q in corner if score(q)),key=special)
def main():
    lists={A:roots(A) for A in (432,576)}
    logs={}
    for src,budget,mode in [('stage1',6000000,0),('stage2',33000000,0),('deep',0,0),
                             ('positive1',36000000,1),('positive2',160000000,1),('positive3',0,1)]:
        rows={}
        with open(src+'.tsv') as f:
            for s in csv.DictReader(f,delimiter='\t'):
                A,r,nodes=map(int,(s['area'],s['rank'],s['nodes']))
                q=tuple(int(s[x]) for x in ('w','z','h','a'))
                assert s['f4']==s['f5']=='0'
                assert (A,r) not in rows and r>=0 and q==lists[A][mode][r]
                assert nodes>=0 and s['result'] in ('limit','none')
                if s['result']=='limit':assert budget>0 and nodes==budget+1
                elif budget>0:assert nodes<=budget
                rows[A,r]=s
        logs[src]=rows
    for A,mode in [(576,0),(432,0),(432,1)]:
        required=lists[A][mode]
        stages=['positive1','positive2','positive3'] if mode else ['stage1','stage2','deep']
        found=Counter();total=0;missing=[]
        filename=('positive' if mode else 'ordinary')+str(A)+'.csv'
        with open(filename,'w') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['area','rank','w','z','h','a','score','stage','result','nodes'])
            for r,q in enumerate(required):
                assert (A,r) in logs[stages[0]]
                done=[s for s in stages if (A,r) in logs[s] and logs[s][A,r]['result']=='none']
                assert len({logs[s][A,r]['nodes'] for s in done})<=1
                stage=done[0] if done else next(s for s in reversed(stages) if (A,r) in logs[s])
                rec=logs[stage][A,r]
                if done:found[stage]+=1;total+=int(rec['nodes'])
                else:missing.append(r)
                w.writerow([A,r,*q,score(q),stage,rec['result'],rec['nodes']])
        print(filename,'conclusive runs',dict(found),'nodes',total,'unresolved',len(missing))
        if len(missing)<30:print('    open ranks',missing)
        if A==576 or mode:assert not missing
if __name__=='__main__':main()


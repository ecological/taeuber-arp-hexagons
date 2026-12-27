"""Cross-check the seven largest late root cases under a second split of the search."""
from pathlib import Path
from collections import Counter
if not __debug__:raise RuntimeError("Assertions required")
base=Path('logs/320')
def nodes(file):
    row=file.read_text().split()
    assert row[:7]==['40','320','30','32','242','34','none']
    return int(row[7])
def starts(group):
    return {int(j):int(t) for j,cl,t in [line.split() for line in (base/f't{group}').read_text().splitlines()]}
rs={150}|{j for j in starts(1) if j>=109}
primary=nodes(base/'p0')-starts(0)[150]+nodes(base/'p1')-starts(1)[109]
tasks=set()
other=0
for g in range(7):
    subdir=base/'repeat'
    other+=nodes(subdir/f'p{g}')
    for line in (subdir/f't{g}').read_text().splitlines():
        tag,u,v,t=line.split()
        u,v=int(u),int(v)
        assert tag=='task' and u in rs and (v+71*u)%7==g and (u,v) not in tasks
        tasks.add((u,v))
# Each worker includes the empty node and all seven selected root nodes.
other-=7*(len(rs)+1)
other+=len(rs)
assert other==primary
print('Repeated roots',sorted(rs),'Second choices',len(tasks),'Both counts',primary)
print('Total area 320 nodes adjusted for shared empty root', sum(nodes(base/f'p{i}') for i in range(6))-5)

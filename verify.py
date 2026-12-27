"""Quick record and geometry checks for the prepared archive. No network or compiler."""
import csv,sys,os
from pathlib import Path
import subprocess,hashlib
from collections import Counter
if not __debug__:raise RuntimeError('Use Python without -O')
os.chdir(Path(__file__).resolve().parent)
if Path("SHA256SUMS").exists():
    for line in Path('SHA256SUMS').read_text().splitlines():
        checksum,filename=line.split('  ',1)
        assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()==checksum,filename
    print('Archive checksums passed',flush=True)
def go(where,*args):
    subprocess.run([sys.executable,*args],cwd=where,check=True)
go('proof','bounds.py')
go('proof','certify.py',*[str(s.relative_to('proof')) for s in sorted(Path('proof/examples').glob('*.csv'))],
   'old231.csv','control.csv','../search/score_recovered.csv','../search/v2_recovered.csv')
go('search','audit.py')
go('search','sides.py')
go('search/previous','control_check.py')
go('search/previous','split_audit.py')
go('search/previous','check.py')
s=list(csv.DictReader(open('search/previous/summary.csv')))
assert [int(q['side']) for q in s]==list(range(1,50))
assert [(q['side'],q['unresolved counts']) for q in s if q['status']!='excluded']==[('48','24 32')]
divs=sum(int(q['proper divisors']) for q in s)
searched=sum(int(q['searched']) for q in s)
assert (divs,searched)==(1027,272)
total=0
for fn,area,roots,nodes in [('positive432',432,22,2493138399),('ordinary576',576,159,12115287821)]:
    r=list(csv.DictReader(open('search/'+fn+'.csv')))
    assert [int(q['rank']) for q in r]==list(range(roots))
    assert all(int(q['area'])==area and q['result']=='none' for q in r)
    assert sum(int(q['nodes']) for q in r)==nodes
    total+=nodes
    print('Side 48,',13824//area,'pieces, excluded with',roots,'roots and',nodes,'nodes.')
print('Full coverage of',divs,'proper divisors through 49. New conclusive traversals total',total,'nodes.')
print('Record and geometry checks passed. See REPRODUCING.md for a full search replay.')


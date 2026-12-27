"""Repeat all placement cases other than the two new rank searches. Run from search/previous/."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv,subprocess,argparse,tempfile
from check import classes
if not __debug__:raise RuntimeError("Enable assertions")
p=argparse.ArgumentParser(description=__doc__)
g=p.add_mutually_exclusive_group(required=True)
g.add_argument('--side',type=int,choices=range(1,50))
g.add_argument('--all',action='store_true')
p.add_argument('--workers',type=int,default=4)
args=p.parse_args()
assert args.workers>0
tasks=[]
for n in (range(1,50) if args.all else [args.side]):
    V=6*n*n
    inventory=classes(n)
    for a in range(1,V):
        if V%a or inventory[a]<V//a:continue
        if n==48 and a in (432,576):continue
        tasks.append((n,a,inventory[a]))
if args.all:assert len(tasks)==270
tasks.sort(key=lambda t: (t[0]==40,6*t[0]*t[0]//t[1]),reverse=True)
with tempfile.TemporaryDirectory() as d:
    exe=d+'/corners'
    subprocess.run(['g++','-O3','-std=c++17','corners.cpp','-o',exe],check=True)
    def launch(t):
        n,a,c=t
        line=subprocess.run([exe,str(n),'0',str(a)],capture_output=True,text=True,check=True).stdout
        row=line.split()
        if len(row)!=9 or list(map(int,row[:4]))!=[n,a,6*n*n//a,c] or row[6]!='none':
            raise ValueError((t,line))
        print(line.strip(),flush=True)
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        list(workers.map(launch,tasks))
print('Conclusive baseline traversals:',len(tasks))
if args.all or args.side==48:print('Run search/replay.py separately for the two area cases 432 and 576 at side 48.')


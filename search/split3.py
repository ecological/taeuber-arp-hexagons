"""Split root 91 after second template 28 by its third template. Intended as a consistency check."""
import sys, subprocess, tempfile, concurrent.futures, pathlib
from pathlib import Path
if not __debug__:raise RuntimeError("Assertions required")
engine, area, rank, workers, budget=sys.argv[1:]
assert engine=='v2' and area=='576' and rank=='91'
assert engine in ('score','v2') and area in ('432','576')
code=Path(engine+'.cpp').read_text()
needle='if(!push(dep,best.v,best.d,idx))continue;'
assert code.count(needle)==1
code=code.replace(needle,needle+"""
   if(dep==1 && idx!=28)continue;
   if(dep==2){
      if(group<0){cerr<<"NEXT "<<idx<<endl;continue;}
      if(group!=idx)continue;
   }
""")
with tempfile.TemporaryDirectory() as d:
    out=d+'/branch'
    subprocess.run(['g++','-O3','-march=native','-std=c++17','-x','c++','-','-o',out],input=code,text=True,check=True)
    def trial(group):
        run=subprocess.run([out,'48',budget,area,str(group),'1'],input=rank+'\n',text=True,capture_output=True,check=True)
        if group==-1:return [int(line.split()[1]) for line in run.stderr.splitlines() if line.startswith('NEXT ')]
        rec=run.stdout.split()
        assert rec[0]==rank and rec[2] in ('none','limit'),run.stdout
        print(group,rec[2],int(rec[1])-2,flush=True)
        return rec[2],int(rec[1])-2
    jobs=trial(-1)
    assert len(set(jobs))==len(jobs)>0
    print('All third templates',*jobs,flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=int(workers)) as ex:res=list(ex.map(trial,jobs))
    print('Finished',sum(t=='none' for t,n in res),'of',len(jobs),'nodes',1+sum(n for t,n in res),flush=True)


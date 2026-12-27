"""Repeat the conclusive side-48 traversals. Each worker receives one area per process."""
from pathlib import Path
import subprocess,csv,argparse,concurrent.futures,tempfile,sys
if not __debug__:raise RuntimeError('Use assertions')
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--workers',type=int,default=4)
p.add_argument('--portable',action='store_true',help='build without CPU-specific SIMD')
p.add_argument('--area',type=int,choices=(432,576))
p.add_argument('--ranks',type=int,nargs='+')
p.add_argument('--strict',action='store_true',help='also require identical node counts (GCC 14.2 ordering)')
args=p.parse_args()
if args.ranks is not None and not args.area:p.error('--ranks requires --area')
if args.workers<1:p.error('use at least one worker')
if args.portable:subprocess.run([sys.executable,'build.py'],check=True)
def run():
    chosen=[]
    for a,fn in [(432,'positive432.csv'),(576,'ordinary576.csv')]:
        if args.area and args.area!=a:continue
        with open(fn) as f:
            rows=list(csv.DictReader(f))
        assert [int(q['rank']) for q in rows]==list(range({432:22,576:159}[a]))
        for r in rows:
            if args.ranks is not None and int(r['rank']) not in args.ranks:continue
            assert r['result']=='none'
            eng='score' if a==432 else ('search' if r['stage']=='stage1' else 'v2')
            chosen.append((eng,r))
    if not chosen or (args.ranks and len(set(args.ranks))!=len(chosen)):p.error('check the rank range')
    exe={}
    for name in sorted(set(v[0] for v in chosen)):
        if args.portable and name!='search':
            exe[name]='./'+name+'_portable'
        else:
            exe[name]=tmp+'/'+name
            flags=[] if args.portable else ['-march=native']
            subprocess.run(['g++','-O3','-std=c++17',*flags,name+'.cpp','-o',exe[name]],check=True)
    def one(job):
        eng,rec=job
        a,r=rec['area'],rec['rank']
        x=subprocess.run([exe[eng],'48','0',a],input=r+'\n',capture_output=True,text=True,check=True)
        s=x.stdout.split()
        if len(s)!=12 or s[2]!='none':raise ValueError(x.stdout)
        assert s[0]==r and s[6:]==[rec[k] for k in ['w','z','h','a']]+['0','0']
        if args.strict:assert s[1]==rec['nodes'],(a,r,rec['nodes'],s[1])
        print(a,eng,x.stdout.strip(),flush=True)
        return int(s[1])
    chosen.sort(key=lambda k:-int(k[1]['nodes']))
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        total=sum(ex.map(one,chosen))
    print('All',len(chosen),'selected roots excluded,',total,'nodes.')
with tempfile.TemporaryDirectory() as tmp:run()


"""Use the independent hull checker on the production solver's side 504 control."""
import sys,csv,tempfile
from pathlib import Path
sys.path.insert(0,str(Path('../../proof').resolve()))
from certify import check
with tempfile.TemporaryDirectory() as t:
    fname=Path(t)/'control.csv'
    with fname.open('w') as f:
        w=csv.writer(f)
        w.writerow('side tile area xmin xmax ymin ymax zmin zmax'.split())
        i=0
        for line in Path('control.log').read_text().splitlines():
            if line.startswith('piece '):
                i+=1
                w.writerow([504,i,169344,*map(int,line.split()[1:7])])
    if i!=9: raise ValueError('wrong number of pieces')
    check(str(fname))

"""Verify three perfect partitions on the same regular hexagon.
Only the number of parallelograms is shared. Their dimensions can differ.
"""
from math import lcm
from pathlib import Path
from tempfile import TemporaryDirectory
from effective import generate
from hexagons import board
from check_board import read_csv,verify,require


def main():
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/"ring.csv"
        generate(38,path)
        rows=read_csv(path)
    ring=(rows[0][1],{row[2]:row[3:] for row in rows})
    cases={1443:board(1443),1444:ring,1445:board(1445)}
    side=lcm(*(s for s,_ in cases.values()))
    print("Common integer side has",len(str(side)),"digits")
    for n,(s,data) in cases.items():
        multiple=side//s
        require(multiple*s==side,"wrong dilation")
        shapes=verify(n,side,{i:tuple(v*multiple for v in tile) for i,tile in data.items()})
        require(shapes['para']==1443 and shapes[6]==int(n==1444)
                and shapes[5]==2*int(n==1445),"unexpected shape inventory")
        print("PASS",n,dict(shapes))

if __name__=="__main__":
    main()

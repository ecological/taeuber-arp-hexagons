"""Reproducible vector illustration. Run from proof/ with ReportLab installed."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from math import sqrt
from certify import hull
from csv import reader
def draw(c,X,Y,r,file):
    with open(file) as f:
        rows=reader(f);next(rows)
        for row in rows:
            n,i,a,*s=map(int,row)
            pts=hull(tuple(zip(s[::2],s[1::2])))
            p=c.beginPath()
            for j,(x,y,z) in enumerate(pts):
                (p.lineTo if j else p.moveTo)(X+(x+y/2)*r/n,Y+y*sqrt(.75)*r/n)
            p.close()
            base=['#B6E4DC','#88CCBE','#5DB5AF','#439F9C','#298487']
            col=('#F1AB70' if len(pts)==4 else '#D5BADE' if len(pts)==5 else base[min(4,a//1800)])
            c.setFillColor(HexColor(col));c.setStrokeColor(HexColor('#112F43'))
            c.setLineJoin(1);c.setLineWidth(.6);c.drawPath(p,fill=1,stroke=1)
c=canvas.Canvas('compare.pdf',pagesize=(490,189))
draw(c,115,94.5,107,'old231.csv')
draw(c,375,94.5,107,'examples/231.csv')
c.save()

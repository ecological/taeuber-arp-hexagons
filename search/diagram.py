"""Draw exact corner incidences for area 432. Run from search/ with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from math import sqrt
from pathlib import Path
from itertools import combinations
from audit import score
c=Canvas('scores.pdf',pagesize=(500,116))
def color(s):return HexColor('#'+s)
ink=color('142F3C');sea=color('096F72');orange=color('CF5427')
def draw(q,j):
    w,z,h,a=q
    assert score(q)==j and 2*(w+a)*h-a*a-(w+h-z)**2==432
    X=j*168+33;Y=37
    scale=3.62
    xy=lambda x,y:(X+scale*(x+y*.5),Y+scale*y*sqrt(.75))
    pts=[(0,0),(w,0),(w,z-w),(z-h,h),(-a,h),(-a,a)]
    c.setLineWidth(1.35);c.setStrokeColor(color('A4B1B8'));c.setDash(2,2)
    c.line(*xy(-21,21),*xy(0,0));c.line(*xy(0,0),*xy(35,0));c.setDash()
    p=c.beginPath()
    for i,v in enumerate(pts):(p.moveTo if i==0 else p.lineTo)(*xy(*v))
    p.close()
    c.setFillColor(color('BAE5DC'));c.setStrokeColor(sea);c.setLineWidth(1.2);c.drawPath(p,fill=1,stroke=1)
    c.setFillColor(ink);c.setLineWidth(2.3);c.setStrokeColor(ink)
    for pt,acute in [((w,0),z==w),((-a,a),a==h)]:
        c.line(*xy(0,0),*xy(*pt))
        c.setFillColor(orange if acute else ink)
        c.circle(*xy(*pt),3.35,fill=1,stroke=0)
    c.setFillColor(ink);c.rect(X-2.7,Y-2.7,5.4,5.4,fill=1,stroke=0)
    c.setFont('Helvetica-Bold',10);c.setFillColor(sea)
    c.drawCentredString(80+168*j,17,'SCORE  '+str(j))
    c.setFont('Helvetica',8.7);c.setFillColor(ink)
    c.drawCentredString(80+168*j,5,'(%d, %d, %d, %d)'%q)
for j,q in enumerate([(18,20,11,9),(32,32,7,3),(18,18,12,12)]):draw(q,j)
c.save()


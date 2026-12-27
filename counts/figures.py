"""Draw vector diagrams from the geometric coordinates. Optional, needs ReportLab."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from math import sqrt
from hexagons import board
from check_board import hull
from ring import ring
from fractions import Fraction as F

INK='#123443'
ORANGE='#ED8152'
tones=['#D3EBE8','#8CC6C2','#438E97','#82B7C6','#C0D6E7','#7298B9','#B9D8CE','#8FB4A9','#A1C7CF']
def draw(c,x0,y0,rad,side,pts,col,th=0.6):
    path=c.beginPath()
    for i,(x,y,*_) in enumerate(pts):
        p=x0+rad*(float(x/side)+.5*float(y/side)),y0+rad*sqrt(.75)*float(y/side)
        (path.lineTo if i else path.moveTo)(*p)
    path.close()
    c.setFillColor(HexColor(col))
    c.setLineWidth(th)
    c.setStrokeColor(HexColor(INK))
    c.setLineJoin(1)
    c.drawPath(path,fill=1,stroke=1)

def caption(c,x,y,t,size=9):
    c.setFillColor(HexColor(INK))
    c.setFont('Helvetica-Bold',size)
    c.drawCentredString(x,y,t)

def board_figure(c,n,x,y,R):
    s,tiles=board(n)
    for i,row in tiles.items():
        pts=hull(tuple(zip(row[::2],row[1::2])))
        draw(c,x,y,R,s,pts,ORANGE if len(pts)==5 else tones[(i*2+i//4)%len(tones)],0.34)

def ring_figure(c,k,x,y,R,labels=False):
    for i,(w,h,f) in enumerate(ring(k)):
        draw(c,x,y,R,k,[f(0,0),f(w,0),f(w,h),f(0,h)],tones[(i%4)*2],.65)
        if labels:
            u,v=f(w/2,h/2)
            caption(c,x+R*(u+.5*v)/k,y+R*sqrt(.75)*v/k-3,'ABCD'[i%4])
    draw(c,x,y,R,k,hull(((-1,1),)*3),ORANGE,0.7)

if __name__=='__main__':
    c=canvas.Canvas('gallery.pdf',pagesize=(500,161))
    board_figure(c,153,85,88,81)
    ring_figure(c,10,250,88,81)
    board_figure(c,74,415,88,81)
    for x,t in [(85,'153  /  parallelograms'),(250,'One central hexagon'),(415,'74  /  two pentagons')]:
        caption(c,x,2,t,9)
    c.save()
    c=canvas.Canvas('geometry.pdf',pagesize=(475,188))
    ring_figure(c,10,105,94,103,True)
    # The corresponding projection of the four rectangles and central square.
    x,y=274,4
    for i,(a,b,w,h) in enumerate([(0,0,4,3),(0,3,3,7),(3,4,7,6),(4,0,6,4),(3,3,1,1)]):
        c.setFillColor(HexColor(tones[2*i] if i<4 else ORANGE))
        c.setLineWidth(.75)
        c.setStrokeColor(HexColor(INK))
        c.rect(x+18*a,y+18*b,18*w,18*h,stroke=1,fill=1)
        if i<4:caption(c,x+18*(a+w/2),y+18*(b+h/2)-3,'ABCD'[i])
    c.save()

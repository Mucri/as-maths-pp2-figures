import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson13-derivatives-exp-ln-trig/'
e=math.e
# Fig 13.1 y = e^x with tangents at x = 0 and x = 1
f=Fig(640,540)
rich_legend(f,40,30,[(BLUE,[("y = e",0),("x",1)],None),(ORANGE,[("tangent at x = 0: y = x + 1",0)],'10,6'),(GREEN,[("tangent at x = 1: y = ex",0)],'4,6')],size=18,maxw=580)
ax=Axes(f,(80,110,500,370),(-2.5,2.0),(-1,6))
ax.grid([-2,-1,1,2],[1,2,3,4,5])
ax.axes(xticks=[-2,-1,1,2],yticks=[1,2,3,4,5])
ax.func(lambda x:math.exp(x),BLUE,4.5)
ax.func(lambda x:x+1,ORANGE,3,'10,6')
ax.func(lambda x:e*x,GREEN,3,'4,6')
ax.dot(0,1,RED,7); ax.label(0,1,"(0, 1): gradient 1",dx=-14,dy=-18,color=RED,anchor="end",size=16)
ax.dot(1,e,RED,7); ax.label(1,e,"(1, e): gradient e",dx=16,dy=28,color=RED,anchor="start",size=16)
f.save(OUT+'fig13-1-gradient-of-ex.png')
# Fig 13.2 y = e^{2x} - 6x
xm=0.5*math.log(3); ym=3-3*math.log(3)
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = e",0),("2x",1),("− 6x",0)],None)])
ax=Axes(f,(80,80,500,370),(-1.0,1.6),(-3,7))
ax.grid([-0.5,0.5,1,1.5],[2,4,6])
ax.axes(xticks=[-0.5,1,1.5],yticks=[2,4,6])
ax.func(lambda x:math.exp(2*x)-6*x,BLUE,4.5)
ax.arrow(-0.05,-1.6,xm-0.05,ym-0.12,RED); ax.dot(xm,ym,RED,7)
for k,tx in enumerate(["minimum","(½ ln 3, 3 − 3 ln 3)","≈ (0.549, −0.296)"]): ax.label(-0.97,-1.2-0.5*k,tx,color=RED,size=15,anchor="start")
f.save(OUT+'fig13-2-stationary-point.png')
print('ok')

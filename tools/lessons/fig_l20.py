import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson20-iterative-methods/'
def cobweb(ax,F,x1,n,color):
    x=x1; ax.line(x,ax.yr[0],x,F(x),color,2,'4,4')
    for _ in range(n):
        y=F(x); ax.line(x,y,y,y,color,2.5); ax.line(y,y,y,F(y),color,2.5); x=y
# Fig 20.1 converging: x = 3 - ln x
f=Fig(640,540)
rich_legend(f,40,30,[(BLUE,[("y = 3 − ln x",0)],None),(GREY,[("y = x",0)],'8,6'),(RED,[("iterations from x₁ = 1.5",0)],None)],size=17,maxw=580)
ax=Axes(f,(80,110,500,380),(1.2,3.0),(1.2,3.0))
ax.grid([1.5,2,2.5],[1.5,2,2.5])
ax.axes(xticks=[1.5,2,2.5],yticks=[1.5,2,2.5],origin=False)
ax.func(lambda x:3-math.log(x),BLUE,4.5); ax.func(lambda x:x,GREY,3,'8,6')
cobweb(ax,lambda x:3-math.log(x),1.5,6,RED)
a=2.20794; ax.dot(a,a,NAVY,6); ax.arrow(2.6,1.7,a+0.03,a-0.05,NAVY); ax.label(2.6,1.7,"root α ≈ 2.208",dy=24,color=NAVY,size=16)
f.save(OUT+'fig20-1-converging-cobweb.png')
# Fig 20.2 diverging: x = e^(3-x)
f=Fig(640,540)
rich_legend(f,40,30,[(BLUE,[("y = e",0),("3 − x",1)],None),(GREY,[("y = x",0)],'8,6'),(RED,[("iterations from x₁ = 2.2",0)],None)],size=17,maxw=580)
ax=Axes(f,(80,110,500,380),(1.2,3.0),(1.2,3.0))
ax.grid([1.5,2,2.5],[1.5,2,2.5])
ax.axes(xticks=[1.5,2,2.5],yticks=[1.5,2,2.5],origin=False)
ax.func(lambda x:math.exp(3-x),BLUE,4.5); ax.func(lambda x:x,GREY,3,'8,6')
cobweb(ax,lambda x:math.exp(3-x),2.2,5,RED)
a=2.20794; ax.dot(a,a,NAVY,6); ax.arrow(1.6,1.75,a-0.04,a-0.05,NAVY); ax.label(1.6,1.75,"α ≈ 2.208",dy=24,color=NAVY,size=16)
f.save(OUT+'fig20-2-diverging-cobweb.png')
print('ok')

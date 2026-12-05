import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson18-trapezium-rule/'
def traps(ax,fn,a,b,n,color):
    h=(b-a)/n
    for i in range(n):
        x0,x1=a+i*h,a+(i+1)*h; y0,y1=fn(x0),fn(x1)
        ax.f.add('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" fill-opacity="0.22" stroke="%s" stroke-width="2.5"/>'
                 % (ax.X(x0),ax.Y(0),ax.X(x0),ax.Y(y0),ax.X(x1),ax.Y(y1),ax.X(x1),ax.Y(0),color,color))
# Fig 18.1 sqrt(1+x^3), 4 strips
fn=lambda x:math.sqrt(1+x**3)
f=Fig(640,500)
rich_legend(f,40,34,[(BLUE,[("y = √(1 + x",0),("3",1),(")",0)],None),(ORANGE,[("4 trapezia, h = 0.5",0)],None)],size=17,maxw=580)
ax=Axes(f,(80,90,500,350),(0,2.3),(0,3.4))
ax.grid([0.5,1,1.5,2],[1,2,3])
ax.axes(xticks=[0.5,1,1.5,2],yticks=[1,2,3])
traps(ax,fn,0,2,4,ORANGE)
ax.func(fn,BLUE,4.5,xr=(0,2.2))
for i,yv in enumerate([1.0,1.0607,1.4142,2.0917,3.0]):
    ax.label(0.5*i,yv,"y"+"₀₁₂₃₄"[i],dx=(14 if i==0 else -14),dy=-10,color=NAVY,anchor=("start" if i==0 else "end"),size=15)
f.save(OUT+'fig18-1-trapezia.png')
# Fig 18.2 two panels: convex (over) and concave (under)
f=Fig(640,420)
f.text(170,30,"Curve bends upwards",18,NAVY); f.text(170,56,"(convex): over-estimate",16,RED)
f.text(470,30,"Curve bends downwards",18,NAVY); f.text(470,56,"(concave): under-estimate",16,GREEN)
fa=lambda x:0.25*x*x+0.3
ax=Axes(f,(50,115,240,250),(0,3.2),(0,3))
ax.axes(xticks=[],yticks=[],origin=False)
traps(ax,fa,0.4,2.8,2,RED); ax.func(fa,BLUE,4,xr=(0.1,3.1))
fb=lambda x:1.6*math.sqrt(x)
ax=Axes(f,(350,115,240,250),(0,3.2),(0,3))
ax.axes(xticks=[],yticks=[],origin=False)
traps(ax,fb,0.3,2.8,2,GREEN); ax.func(fb,BLUE,4,xr=(0.05,3.1))
f.save(OUT+'fig18-2-over-under.png')
print('ok')

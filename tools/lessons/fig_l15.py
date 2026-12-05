import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson15-parametric-implicit/'
# Fig 15.1 x = t - e^{2t}, y = t + e^{2t}, t in [-2.5, 0.6]; tangent at t=0: y = -3x - 2
f=Fig(640,540)
rich_legend(f,40,30,[(BLUE,[("x = t − e",0),("2t",1),(", y = t + e",0),("2t",1)],None),(ORANGE,[("tangent at t = 0: y = −3x − 2",0)],'10,6')],size=17,maxw=580)
ax=Axes(f,(80,110,500,380),(-4,1.2),(-3,4.5))
ax.grid([-3,-2,-1,1],[-2,-1,1,2,3,4])
ax.axes(xticks=[-3,-2,-1,1],yticks=[-2,-1,1,2,3,4])
ts=np.linspace(-3,0.62,600)
ax.curve([t-math.exp(2*t) for t in ts],[t+math.exp(2*t) for t in ts],BLUE,4.5)
ax.func(lambda x:-3*x-2,ORANGE,3,'10,6',xr=(-2.1,0.3))
for tv,dx,dy,an in [(-2,-12,-10,"end"),(-1,14,14,"start"),(0.5,-14,0,"end")]:
    X,Y=tv-math.exp(2*tv),tv+math.exp(2*tv); ax.dot(X,Y,GREY,5); ax.label(X,Y,("t = %g"%tv).replace("-","−"),dx=dx,dy=dy,color=GREY,anchor=an,size=15)
ax.dot(-1,1,RED,7); ax.label(-1,1,"t = 0: (−1, 1)",dx=-14,dy=-12,color=RED,anchor="end",size=16)
f.save(OUT+'fig15-1-parametric-tangent.png')
# Fig 15.2 x^2 + y^2 = xy + 7
f=Fig(640,600)
rich_legend(f,40,30,[(BLUE,[("x",0),("2",1),("+ y",0),("2",1),("= xy + 7",0)],None),(ORANGE,[("tangent at (1, 3)",0)],'10,6')],size=17,maxw=580)
ax=Axes(f,(90,90,460,460),(-4,4),(-4,4.5))
ax.grid([-3,-2,-1,1,2,3],[-3,-2,-1,1,2,3])
ax.axes(xticks=[-3,-2,-1,1,2,3],yticks=[-3,-2,-1,1,2,3])
xm=math.sqrt(28/3)
xs=np.linspace(-xm,xm,1500)
up=[(x+math.sqrt(max(28-3*x*x,0)))/2 for x in xs]; dn=[(x-math.sqrt(max(28-3*x*x,0)))/2 for x in xs]
ax.curve(list(xs)+list(xs[::-1]),up+dn[::-1],BLUE,4.5,clip=False)
ax.func(lambda x:3+(x-1)/5,ORANGE,3,'10,6',xr=(-3.5,3.8))
ax.dot(1,3,RED,7); ax.label(1,3,"(1, 3)",dx=-10,dy=-12,color=RED,anchor="end",size=16)
r=math.sqrt(21)/3
ax.dot(r,2*r,GREEN,7); ax.label(r,4.15,"(√21/3, 2√21/3)",color=GREEN,size=15); ax.line(r,3.2,r,3.95,GREEN,1.5)
ax.dot(-r,-2*r,GREEN,7); ax.label(-r,-2*r,"(−√21/3, −2√21/3)",dx=12,dy=20,color=GREEN,anchor="start",size=15)
f.save(OUT+'fig15-2-implicit-curve.png')
print('ok')

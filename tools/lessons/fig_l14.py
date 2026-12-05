import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson14-product-quotient-rules/'
pf={math.pi/4:"π/4",math.pi/2:"π/2",3*math.pi/4:"3π/4",math.pi:"π"}
# Fig 14.1 y = e^{2x} sin x on [0, pi]
xs=2.677945044588987; ys=math.exp(2*xs)*math.sin(xs)
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = e",0),("2x",1),("sin x",0)],None)])
ax=Axes(f,(90,80,490,370),(0,math.pi+0.1),(-10,115))
ax.grid(list(pf),[25,50,75,100])
ax.axes(xticks=list(pf),yticks=[25,50,75,100],xfmt=lambda t:pf[t])
ax.func(lambda x:math.exp(2*x)*math.sin(x),BLUE,4.5,xr=(0,math.pi))
ax.dot(xs,ys,RED,7); ax.label(xs,ys,"maximum (2.68, 94.7)",dx=-14,dy=-12,color=RED,anchor="end",size=17)
ax.line(xs,0,xs,ys,RED,2,'5,6')
f.save(OUT+'fig14-1-product-maximum.png')
# Fig 14.2 y = ln x / x
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = (ln x)/x",0)],None)])
ax=Axes(f,(90,90,490,360),(0,10.5),(-1.2,0.6))
ax.grid([2,4,6,8,10],[-1,-0.5,0.5])
ax.axes(xticks=[2,4,6,8,10],yticks=[-1,-0.5,0.5])
ax.func(lambda x:math.log(x)/x,BLUE,4.5,xr=(0.45,10.4))
ax.dot(math.e,1/math.e,RED,7); ax.label(math.e,1/math.e,"maximum (e, 1/e)",dx=0,dy=-16,color=RED,size=17)
ax.dot(1,0,GREEN,6); ax.label(1,0,"(1, 0)",dx=-12,dy=-12,color=GREEN,anchor="end",size=16)
f.save(OUT+'fig14-2-quotient-maximum.png')
print('ok')

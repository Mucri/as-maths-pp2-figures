import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson11-double-angle-formulae/'
M='−'
r=np.radians
dfmt=lambda t:("%d°"%t).replace("-",M)
pfmt={math.pi/2:"π/2",math.pi:"π",3*math.pi/2:"3π/2",2*math.pi:"2π"}
# Fig 11.1: y = sin^2 x and y = 1/2 - 1/2 cos 2x (same curve), with y = 1/2 dashed
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = sin",0),("2",1),("x",0)],None),(ORANGE,[("y = ½ − ½ cos 2x",0)],'10,8')])
ax=Axes(f,(80,90,500,360),(0,365),(-0.3,1.25))
ax.grid([90,180,270,360],[0.5,1])
ax.axes(xticks=[90,180,270,360],yticks=[0.5,1],xfmt=dfmt)
ax.line(0,0.5,360,0.5,GREY,2,'4,6')
ax.func(lambda x:math.sin(r(x))**2,BLUE,7)
ax.func(lambda x:0.5-0.5*math.cos(r(2*x)),ORANGE,3,'10,8')
ax.label(300,0.5,"mean value ½",dx=0,dy=-10,color=GREY,size=16)
f.save(OUT+'fig11-2-sin-squared.png')
# Fig 11.2: y = sin 2x and y = cos x on [0, 2pi]
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = sin 2x",0)],None),(ORANGE,[("y = cos x",0)],'10,6')])
ax=Axes(f,(80,90,500,360),(0,2*math.pi+0.12),(-1.3,1.3))
ax.grid([math.pi/2,math.pi,3*math.pi/2,2*math.pi],[-1,-0.5,0.5,1])
ax.axes(xticks=[math.pi/2,math.pi,3*math.pi/2,2*math.pi],yticks=[-1,1],xfmt=lambda t:pfmt[t])
ax.func(lambda x:math.sin(2*x),BLUE,4.5)
ax.func(lambda x:math.cos(x),ORANGE,4,'10,6')
for xv,lab,dx,dy,an in [(math.pi/6,"π/6",0,-14,"middle"),(math.pi/2,"π/2",-14,-12,"end"),(5*math.pi/6,"5π/6",0,-14,"middle"),(3*math.pi/2,"3π/2",14,-12,"start")]:
    ax.dot(xv,math.cos(xv),RED,7); ax.label(xv,math.cos(xv),lab,dx=dx,dy=dy,color=RED,size=17,anchor=an)
for t in [math.pi/2,math.pi,3*math.pi/2,2*math.pi]:
    f.text(ax.X(t),ax.Y(0)+24,pfmt[t],17,"#4A5568","middle",bold=False)
f.save(OUT+'fig11-1-sin2x-cosx.png')
print('ok')

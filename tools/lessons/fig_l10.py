import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson10-compound-angle-formulae/'
M='−'
r=np.radians
dfmt=lambda t:("%d°"%t).replace("-",M)
# Fig 10.1
f=Fig(640,520)
rich_legend(f,60,34,[(BLUE,[("y = sin(x + 60°)",0)],None),(RED,[("y = sin x + sin 60°",0)],'10,6')])
ax=Axes(f,(80,80,500,400),(0,365),(-1.5,2.0))
ax.grid([90,180,270,360],[-1,-0.5,0.5,1,1.5])
ax.axes(xticks=[90,180,270,360],yticks=[-1,-0.5,0.5,1,1.5],xfmt=dfmt)
ax.func(lambda x:math.sin(r(x+60)),BLUE,4.5)
ax.func(lambda x:math.sin(r(x))+math.sin(r(60)),RED,4,'10,6')
ax.dot(30,1,BLUE,6); ax.label(30,1,"(30°, 1)",dx=0,dy=28,color=BLUE,size=16)
ax.dot(30,0.5+math.sqrt(3)/2,RED,6); ax.label(30,0.5+math.sqrt(3)/2,"(30°, 1.37)",dx=12,dy=24,color=RED,anchor="start",size=16)
f.save(OUT+'fig10-1-not-distributive.png')
# Fig 10.2
t1=math.degrees(math.atan(math.sqrt(3)/5)); t2=t1+180
f=Fig(640,520)
rich_legend(f,60,34,[(BLUE,[("y = cos(θ + 30°)",0)],None),(ORANGE,[("y = 2 sin θ",0)],'10,6')])
ax=Axes(f,(80,80,500,400),(0,365),(-2.3,2.3))
ax.grid([90,180,270,360],[-2,-1,1,2])
ax.axes(xticks=[90,180,270,360],yticks=[-2,-1,1,2],xfmt=dfmt,xlabel="θ")
ax.func(lambda x:math.cos(r(x+30)),BLUE,4.5)
ax.func(lambda x:2*math.sin(r(x)),ORANGE,4,'10,6')
ax.dot(t1,2*math.sin(r(t1)),RED,7); ax.label(t1,2*math.sin(r(t1)),"19.1°",dx=12,dy=24,color=RED,anchor="start",size=17)
ax.dot(t2,2*math.sin(r(t2)),RED,7); ax.label(t2,2*math.sin(r(t2)),"199.1°",dx=14,dy=24,color=RED,anchor="start",size=17)
f.save(OUT+'fig10-2-equation.png')
print('ok',t1,t2)

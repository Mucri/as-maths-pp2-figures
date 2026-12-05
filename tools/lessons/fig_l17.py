import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson17-integration-trig-identities/'
pf={math.pi/4:"π/4",math.pi/2:"π/2",3*math.pi/4:"3π/4",math.pi:"π"}
# Fig 17.1 y = cos^2 x on [0, pi/2] shaded; area pi/4 = half the rectangle 1 x pi/2
f=Fig(640,480)
rich_legend(f,60,34,[(BLUE,[("y = cos",0),("2",1),("x",0)],None),(GREY,[("y = ½",0)],'6,6')])
ax=Axes(f,(80,80,500,340),(0,math.pi+0.12),(0,1.2))
ax.grid(list(pf),[0.5,1])
ax.axes(xticks=list(pf),yticks=[0.5,1],xfmt=lambda t:pf[t])
xs=np.linspace(0,math.pi/2,200); ax.shade(xs,[0]*200,[math.cos(v)**2 for v in xs],BLUE,0.22)
ax.line(0,1,math.pi/2,1,GREY,2,'6,6'); ax.line(math.pi/2,0,math.pi/2,1,GREY,2,'6,6')
ax.line(0,0.5,math.pi,0.5,GREY,2,'6,6')
ax.func(lambda x:math.cos(x)**2,BLUE,4.5,xr=(0,math.pi))
ax.label(0.42,0.22,"area = π/4",color=NAVY,size=18)
f.save(OUT+'fig17-1-area-cos-squared.png')
# Fig 17.2 y = tan^2 x on [0, pi/4]
f=Fig(640,480)
rich_legend(f,60,34,[(BLUE,[("y = tan",0),("2",1),("x",0)],None)])
ax=Axes(f,(80,80,500,340),(0,1.15),(0,2.2))
pf2={math.pi/8:"π/8",math.pi/4:"π/4",3*math.pi/8:"3π/8"}
ax.grid(list(pf2),[0.5,1,1.5,2])
ax.axes(xticks=list(pf2),yticks=[0.5,1,1.5,2],xfmt=lambda t:pf2[t])
xs=np.linspace(0,math.pi/4,200); ax.shade(xs,[0]*200,[math.tan(v)**2 for v in xs],ORANGE,0.3)
ax.func(lambda x:math.tan(x)**2,BLUE,4.5,xr=(0,1.1))
ax.line(math.pi/4,0,math.pi/4,1,NAVY,2)
ax.arrow(0.45,1.25,0.62,0.12,NAVY); ax.label(0.45,1.25,"area = 1 − π/4 ≈ 0.215",dx=0,dy=-10,color=NAVY,size=17)
f.save(OUT+'fig17-2-area-tan-squared.png')
print('ok')

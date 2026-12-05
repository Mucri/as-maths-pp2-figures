import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson16-integrating-exp-reciprocal-trig/'
# Fig 16.1 area under y = 2/(2x+1) from 1 to 4
f=Fig(640,480)
rich_legend(f,60,34,[(BLUE,[("y = 2/(2x + 1)",0)],None)])
ax=Axes(f,(80,80,500,340),(0,5.2),(0,2.2))
ax.grid([1,2,3,4,5],[0.5,1,1.5,2])
ax.axes(xticks=[1,2,3,4,5],yticks=[0.5,1,1.5,2])
xs=np.linspace(1,4,200); ax.shade(xs,[0]*200,[2/(2*v+1) for v in xs],BLUE,0.22)
ax.func(lambda x:2/(2*x+1),BLUE,4.5,xr=(0,5.1))
ax.line(1,0,1,2/3,NAVY,2); ax.line(4,0,4,2/9,NAVY,2)
ax.label(2.5,0.12,"area = ln 3 ≈ 1.10",color=NAVY,size=18)
f.save(OUT+'fig16-1-area-ln3.png')
# Fig 16.2 area under y = sec^2(2x) from 0 to pi/6
f=Fig(640,480)
rich_legend(f,60,34,[(BLUE,[("y = sec",0),("2",1),("(2x)",0)],None)])
ax=Axes(f,(80,80,500,340),(0,0.84),(0,4.6))
pf={math.pi/12:"π/12",math.pi/6:"π/6",math.pi/4.5:""}
ax.grid([math.pi/12,math.pi/6],[1,2,3,4])
ax.axes(xticks=[math.pi/12,math.pi/6],yticks=[1,2,3,4],xfmt=lambda t:pf[t])
xs=np.linspace(0,math.pi/6,200); ax.shade(xs,[0]*200,[1/math.cos(2*v)**2 for v in xs],ORANGE,0.25)
ax.func(lambda x:1/math.cos(2*x)**2,BLUE,4.5,xr=(0,0.775))
ax.line(math.pi/6,0,math.pi/6,4,NAVY,2)
ax.line(math.pi/4,0,math.pi/4,4.6,GREY,2,'6,6'); ax.label(math.pi/4,4.3,"x = π/4",dx=-8,color=GREY,anchor="end",size=16)
ax.label(math.pi/12,0.5,"area = √3/2 ≈ 0.866",color=NAVY,size=17)
f.save(OUT+'fig16-2-area-sec2.png')
print('ok')

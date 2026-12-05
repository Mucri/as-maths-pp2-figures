import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson12-r-form/'
r=np.radians; M='−'
dfmt=lambda t:("%d°"%t).replace("-",M)
R=math.sqrt(13); al=math.degrees(math.atan2(2,3))
# Fig 12.1: 3cos, 2sin, and their sum
f=Fig(640,540)
rich_legend(f,40,30,[(GREY,[("y = 3 cos θ",0)],'6,6'),(ORANGE,[("y = 2 sin θ",0)],'12,6'),(BLUE,[("y = 3 cos θ + 2 sin θ",0)],None)],size=17,maxw=580)
ax=Axes(f,(80,110,500,380),(0,365),(-4,4.2))
ax.grid([90,180,270,360],[-3,-2,-1,1,2,3])
ax.axes(xticks=[90,180,270,360],yticks=[-3,-2,-1,1,2,3],xfmt=dfmt,xlabel="θ")
ax.func(lambda x:3*math.cos(r(x)),GREY,3,'6,6')
ax.func(lambda x:2*math.sin(r(x)),ORANGE,3,'12,6')
ax.func(lambda x:3*math.cos(r(x))+2*math.sin(r(x)),BLUE,4.5)
ax.dot(al,R,RED,7); ax.label(al,R,"(33.7°, √13)",dx=12,dy=-12,color=RED,anchor="start",size=17)
ax.dot(al+180,-R,RED,7); ax.label(al+180,-R,"(213.7°, −√13)",dx=0,dy=30,color=RED,size=17)
f.save(OUT+'fig12-1-sum-of-waves.png')
# Fig 12.2: solving 3cos + 2sin = 1
s1,s2=107.58795,319.79218
f=Fig(640,520)
rich_legend(f,60,34,[(BLUE,[("y = √13 cos(θ − 33.7°)",0)],None),(ORANGE,[("y = 1",0)],'10,6')])
ax=Axes(f,(80,90,500,380),(0,365),(-4,4.2))
ax.grid([90,180,270,360],[-3,-2,-1,1,2,3])
ax.axes(xticks=[90,180,270,360],yticks=[-3,-2,-1,1,2,3],xfmt=dfmt,xlabel="θ")
ax.func(lambda x:R*math.cos(r(x-al)),BLUE,4.5)
ax.line(0,1,360,1,ORANGE,3.5,'10,6')
for s,dx,an in [(s1,10,"start"),(s2,-10,"end")]:
    ax.dot(s,1,RED,7); ax.label(s,1,"%.1f°"%s,dx=dx,dy=-12,color=RED,anchor=an,size=17)
f.save(OUT+'fig12-2-solve.png')
print('ok')

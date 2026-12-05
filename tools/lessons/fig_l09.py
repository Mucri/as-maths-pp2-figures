import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson09-sec2-cosec2-identities/'
M='−'
r=np.radians
dfmt=lambda t:("%d°"%t).replace("-",M)
f=Fig(640,540)
rich_legend(f,60,34,[(BLUE,[("y = tan θ + cot θ",0)],None),(GREEN,[("y = 4",0)],'10,6'),(GREY,[("asymptotes",0)],'4,6')])
ax=Axes(f,(80,90,500,400),(-5,365),(-7,7))
ax.grid([90,180,270,360],[-6,-4,-2,2,4,6])
ax.axes(xticks=[90,180,270,360],yticks=[-6,-4,-2,2,6],xfmt=dfmt,xlabel="θ")
for a in (90,180,270,360): ax.line(a,-7,a,7,GREY,2,'4,6')
def g(x):
    s,c=math.sin(r(x)),math.cos(r(x))
    if abs(s)<1e-9 or abs(c)<1e-9: return np.nan
    return s/c+c/s
with np.errstate(all='ignore'):
    ax.func(g,BLUE,4.5,n=6001,xr=(0.2,359.8))
ax.line(-5,4,365,4,GREEN,3,'10,6')
for a,dx,anc in [(15,8,"start"),(75,8,"start"),(195,8,"start"),(255,8,"start")]:
    ax.dot(a,4,RED,7); ax.label(a,4,"%d°"%a,dx=dx,dy=-16,color=RED,anchor=anc,size=17)
ax.label(45,2,"min (45°, 2)",dx=0,dy=30,color=NAVY,size=16)
f.save(OUT+'fig9-1-tan-plus-cot.png')
print('ok')

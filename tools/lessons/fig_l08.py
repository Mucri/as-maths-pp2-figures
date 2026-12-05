import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson08-sec-cosec-cot/'
M='−'
r=np.radians
dfmt=lambda t:("%d°"%t).replace("-",M)
def panel(fname,base,recip,bname,rname,asym,pts,extra=None,yt=(-4,-2,-1,1,2,4)):
    f=Fig(640,520)
    rich_legend(f,60,34,[(ORANGE,[(bname,0)],'10,6'),(BLUE,[(rname,0)],None),(GREY,[("asymptotes",0)],'4,6')])
    ax=Axes(f,(80,80,500,400),(-10,370),(-4.5,4.5))
    ax.grid([90,180,270,360],[-4,-3,-2,-1,1,2,3,4])
    ax.axes(xticks=[90,180,270,360],yticks=list(yt),xfmt=dfmt)
    for a in asym: ax.line(a,-4.5,a,4.5,GREY,2,'4,6')
    ax.func(base,ORANGE,3.5,'10,6',n=2001,xr=(-10,370))
    ax.func(recip,BLUE,4.5,n=4001,xr=(-10,370))
    for (a,b,lab,dx,dy,anc) in pts:
        ax.dot(a,b,RED,6); ax.label(a,b,lab,dx=dx,dy=dy,color=RED,anchor=anc,size=16)
    if extra: extra(ax)
    f.save(OUT+fname)
with np.errstate(all='ignore'):
    panel('fig8-1-sec-graph.png',lambda x:math.cos(r(x)),lambda x:1/math.cos(r(x)) if abs(math.cos(r(x)))>1e-9 else np.nan,
          "y = cos x","y = sec x",[90,270],[(0,1,"(0°, 1)",10,-12,"start"),(180,-1,"(180°, "+M+"1)",0,28,"middle"),(360,1,"(360°, 1)",-10,-12,"end")],yt=(-4,-2,-1,2,4))
    panel('fig8-2-cosec-graph.png',lambda x:math.sin(r(x)),lambda x:1/math.sin(r(x)) if abs(math.sin(r(x)))>1e-9 else np.nan,
          "y = sin x","y = cosec x",[0,180,360],[(90,1,"(90°, 1)",0,-14,"middle"),(270,-1,"(270°, "+M+"1)",0,30,"middle")])
    panel('fig8-3-cot-graph.png',lambda x:math.tan(r(x)) if abs(math.cos(r(x)))>1e-9 else np.nan,lambda x:1/math.tan(r(x)) if abs(math.sin(r(x)))>1e-9 else np.nan,
          "y = tan x","y = cot x",[0,180,360],[(90,0,"(90°, 0)",10,-14,"start"),(270,0,"(270°, 0)",10,-14,"start")])
    # Fig 8.4: sec x = -2.5
    a1=math.degrees(math.acos(-0.4)); a2=360-a1
    def ex(ax):
        ax.line(-10,-2.5,370,-2.5,GREEN,3,'10,6')
        for a in (a1,a2):
            ax.dot(a,-2.5,RED,7)
        ax.label(a1,-2.5,"113.6°",dx=-10,dy=28,color=RED,anchor="end",size=17)
        ax.label(a2,-2.5,"246.4°",dx=10,dy=28,color=RED,anchor="start",size=17)
    f=Fig(640,520)
    rich_legend(f,60,34,[(BLUE,[("y = sec x",0)],None),(GREEN,[("y = "+M+"2.5",0)],'10,6'),(GREY,[("asymptotes",0)],'4,6')])
    ax=Axes(f,(80,80,500,400),(-10,370),(-4.5,4.5))
    ax.grid([90,180,270,360],[-4,-3,-2,-1,1,2,3,4])
    ax.axes(xticks=[90,180,270,360],yticks=[-4,-2,-1,2,4],xfmt=dfmt)
    for a in (90,270): ax.line(a,-4.5,a,4.5,GREY,2,'4,6')
    ax.func(lambda x:1/math.cos(r(x)) if abs(math.cos(r(x)))>1e-9 else np.nan,BLUE,4.5,n=4001)
    ex(ax)
    f.save(OUT+'fig8-4-sec-equation.png')
print('ok')

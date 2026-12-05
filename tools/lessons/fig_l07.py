import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson07-linear-form/'
M='−'
# Fig 7.1: y = 2x^1.5 and ln y against ln x (stacked panels)
f=Fig(640,900)
rich_legend(f,60,34,[(BLUE,[("y = 2x",0),("1.5",1)],None),(ORANGE,[("ln y = 1.5 ln x + ln 2",0)],None)])
f.text(320,74,"Top: y against x (a curve). Bottom: ln y against ln x (a line).",16,NAVY)
ax=Axes(f,(80,110,500,300),(0,4.5),(0,18))
ax.grid([1,2,3,4],[4,8,12,16]); ax.axes(xticks=[1,2,3,4],yticks=[4,8,12,16])
ax.func(lambda x:2*x**1.5,BLUE,4.5,xr=(0,4.4))
for x0 in [1,2,3,4]: ax.dot(x0,2*x0**1.5,BLUE,6)
ax2=Axes(f,(80,500,500,340),(-0.3,1.6),(-0.3,3.0))
ax2.grid([0.5,1,1.5],[1,2,3]); ax2.axes(xticks=[0.5,1,1.5],yticks=[1,2],xlabel="ln x",ylabel="ln y")
ax2.func(lambda X:math.log(2)+1.5*X,ORANGE,4.5,xr=(-0.3,1.6))
for x0 in [1,2,3,4]: ax2.dot(math.log(x0),math.log(2*x0**1.5),ORANGE,6)
ax2.label(0,math.log(2),"intercept ln 2",dx=12,dy=24,color=ORANGE,anchor="start",size=17)
ax2.label(1.05,2.75,"gradient 1.5",color=ORANGE,size=17)
f.save(OUT+'fig7-1-power-law-straightened.png')

def lineplot(fname,xr,yr,xt,yt,m,c,pts,xl,yl,leg,note1,note2):
    f=Fig(640,540)
    rich_legend(f,60,34,[(BLUE,[(leg,0)],None)])
    ax=Axes(f,(80,80,500,400),xr,yr)
    ax.grid(xt,yt); ax.axes(xticks=xt,yticks=yt,xlabel=xl,ylabel=yl)
    ax.func(lambda X:m*X+c,BLUE,4.5)
    (x1,y1),(x2,y2)=pts
    ax.line(x1,y1,x2,y1,GREY,2,'6,5'); ax.line(x2,y1,x2,y2,GREY,2,'6,5')
    for (a,b) in pts: ax.dot(a,b,RED,7)
    ax.dot(0,c,GREEN,7)
    return f,ax
# Fig 7.2 WE1
f,ax=lineplot('',(-0.2,2.6),(0,2.6),[0.5,1,1.5,2,2.5],[0.5,1,1.5,2,2.5],-0.75,2.2,[(0.4,1.9),(2.0,0.7)],"ln x","ln y","ln y = "+M+"0.75 ln x + 2.2","","")
ax.label(0.4,1.9,"(0.4, 1.9)",dx=12,dy=-12,color=RED,anchor="start")
ax.label(2.0,0.7,"(2.0, 0.7)",dx=12,dy=-14,color=RED,anchor="start")
ax.label(0,2.2,"intercept ln k = 2.2",dx=14,dy=-10,color=GREEN,anchor="start")
ax.label(1.2,1.9,"run = 1.6",dx=0,dy=-10,color=GREY,size=17)
ax.label(2.0,1.3,"fall = 1.2",dx=-10,dy=0,color=GREY,anchor="end",size=17)
f.save(OUT+'fig7-2-power-law-line.png')
# Fig 7.3 WE2
f,ax=lineplot('',(-0.3,5),(0,5),[1,2,3,4],[1,2,3,4],0.6,1.9,[(1.5,2.8),(4.0,4.3)],"x","ln y","ln y = 0.6x + 1.9","","")
ax.label(1.5,2.8,"(1.5, 2.8)",dx=-12,dy=-10,color=RED,anchor="end")
ax.label(4.0,4.3,"(4, 4.3)",dx=-12,dy=-12,color=RED,anchor="end")
ax.label(0,1.9,"intercept ln k = 1.9",dx=14,dy=26,color=GREEN,anchor="start")
ax.label(2.75,2.8,"run = 2.5",dy=26,color=GREY,size=17)
ax.label(4.0,3.55,"rise = 1.5",dx=12,color=GREY,anchor="start",size=17)
f.save(OUT+'fig7-3-exponential-law-line.png')
# Fig 7.4 free-fall data
D=[0.5,1.0,1.5,2.0,3.0]; T=[0.319,0.452,0.553,0.639,0.782]
P=[(round(math.log(a),3),round(math.log(b),3)) for a,b in zip(D,T)]
n=(P[-1][1]-P[0][1])/(P[-1][0]-P[0][0]); c=P[0][1]-n*P[0][0]
f=Fig(640,580)
rich_legend(f,60,34,[(RED,[("data points (ln d, ln t)",0)],None),(BLUE,[("line through the end points",0)],None)])
ax=Axes(f,(90,120,480,380),(-0.9,1.3),(-1.35,-0.1))
ax.grid([-0.5,0.5,1],[-1.2,-1.0,-0.8,-0.6,-0.4,-0.2])
ax.axes(xticks=[-0.5,0.5,1],yticks=[-1.0,-0.6,-0.4,-0.2],xlabel="ln d",ylabel="ln t",origin=False)
ax.func(lambda X:n*X+c,BLUE,4)
for a,b in P: ax.dot(a,b,RED,7)
fmt=lambda p:("(%.3f, %.3f)"%p).replace("-",M)
ax.label(P[0][0],P[0][1],fmt(P[0]),dx=14,dy=26,color=RED,anchor="start",size=16)
ax.label(P[-1][0],P[-1][1],fmt(P[-1]),dx=-12,dy=-14,color=RED,anchor="end",size=16)
f.text(330,560,"gradient ≈ 0.50, intercept ≈ "+M+"0.796",17,NAVY)
f.save(OUT+'fig7-4-free-fall-data.png')
print('ok', n, c)

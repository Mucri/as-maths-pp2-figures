import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
import numpy as np, math
OUT='/home/claude/as-maths-pp2-figures/p2-lesson19-locating-roots/'
# Fig 19.1 y = ln x and y = 3 - x
a=2.20794003156932
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = ln x",0)],None),(ORANGE,[("y = 3 − x",0)],'10,6')])
ax=Axes(f,(80,90,500,360),(0,4.6),(-2,3.4))
ax.grid([1,2,3,4],[-1,1,2,3])
ax.axes(xticks=[1,2,3,4],yticks=[-1,1,2,3])
ax.func(lambda x:math.log(x),BLUE,4.5,xr=(0.14,4.5))
ax.func(lambda x:3-x,ORANGE,4,'10,6',xr=(0,4.5))
ax.dot(a,math.log(a),RED,7); ax.line(a,0,a,math.log(a),RED,2,'5,5')
ax.arrow(3.25,2.2,a+0.05,math.log(a)+0.12,RED); ax.label(3.25,2.2,"one root, x ≈ 2.21",dy=-10,color=RED,size=17)
f.save(OUT+'fig19-1-one-root.png')
# Fig 19.2 y = 1/(x - 2)
f=Fig(640,500)
rich_legend(f,60,34,[(BLUE,[("y = 1/(x − 2)",0)],None)])
ax=Axes(f,(80,90,500,360),(0,4.2),(-5,5))
ax.grid([1,2,3,4],[-4,-2,2,4])
ax.axes(xticks=[1,2,3,4],yticks=[-4,-2,2,4])
ax.line(2,-5,2,5,GREY,2,'6,6'); ax.label(2,4.4,"asymptote x = 2",dx=-10,color=GREY,anchor="end",size=16)
ax.func(lambda x:1/(x-2),BLUE,4.5,xr=(0,1.79)); ax.func(lambda x:1/(x-2),BLUE,4.5,xr=(2.21,4.2))
ax.dot(1,-1,RED,7); ax.label(1,-1,"f(1) = −1",dx=-10,dy=26,color=RED,anchor="middle",size=16)
ax.dot(3,1,GREEN,7); ax.label(3,1,"f(3) = 1",dx=0,dy=-14,color=GREEN,size=16)
f.save(OUT+'fig19-2-asymptote.png')
print('ok')

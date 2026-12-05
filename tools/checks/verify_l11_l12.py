from sympy import *
x,t=symbols('x t')
d=lambda v: v*pi/180
# L11 WE1
A=pi-acos(Rational(5,13))  # obtuse with cos=-5/13
print("WE1",nsimplify(sin(2*A)),nsimplify(cos(2*A)),nsimplify(tan(2*A)), simplify(sin(A)))
# WE2 identity
print("WE2",simplify((1-cos(2*x))/sin(2*x)-tan(x)))
# WE3 cos2θ+5 sinθ=3
s=symbols('s'); print("WE3",solve(1-2*s**2+5*s-3,s), [deg for deg in range(0,361) if abs(cos(d(2*deg))+5*sin(d(deg))-3)<1e-9])
# WE4 sin2x=cos x on [0,2pi]
print("WE4",solveset(sin(2*x)-cos(x),x,Interval(0,2*pi)))
# WE5 tan2θ=3tanθ on [0,180]
print("WE5",[deg for deg in range(0,181) if deg!=45 and deg!=135 and deg!=90 and abs(tan(d(2*deg))-3*tan(d(deg)))<1e-9])
# triple angle
print("sin3x",simplify(expand_trig(sin(3*x))-(3*sin(x)-4*sin(x)**3)))
print("cos4-sin4",simplify(cos(x)**4-sin(x)**4-cos(2*x)))
# Practice
A=pi-asin(Rational(3,5)); print("Q1",nsimplify(sin(2*A)),nsimplify(cos(2*A)),nsimplify(tan(2*A)))
print("Q2",nsimplify(2*sin(pi/12)*cos(pi/12)),nsimplify(cos(pi/8)**2-sin(pi/8)**2),nsimplify(2*tan(pi/8)/(1-tan(pi/8)**2)))
print("Q3",[deg for deg in range(0,361) if abs(cos(d(2*deg))-cos(d(deg)))<1e-9])
import math
f=lambda q:3*math.sin(2*q)-2*math.sin(q)
print("Q4",sorted(set(round(math.degrees(r),1) for r in nsolve_list(f) )) if False else None)
c=Rational(1,3); r1=math.degrees(math.acos(1/3)); print("Q4 roots",0,180,360,round(r1,1),round(360-r1,1), f(math.radians(r1)))
print("Q5a",simplify(4*sin(x)**2*cos(x)**2-(1-cos(4*x))/2))
print("Q5b",[k/2 for k in range(0,361) if 0<k/2<180 and abs(8*math.sin(math.radians(k/2))**2*math.cos(math.radians(k/2))**2-1)<1e-9])
print("==== L12")
import math
D=math.degrees
def Rcos(a,b):  # a cos + b sin = R cos(θ-α)
    return math.hypot(a,b), D(math.atan2(b,a))
print("WE1 sqrt3 sin+cos = R sin(θ+α):", math.hypot(math.sqrt(3),1), D(math.atan(1/math.sqrt(3))))
print("WE2 5sin-2cos:",math.sqrt(29),D(math.atan(2/5)))
R,a=Rcos(8,15); print("WE3",R,a,a+180, 1/(20-17))
R,a=Rcos(3,2); b=D(math.acos(1/R)); sols=sorted([(a+b)%360,(a-b)%360]); print("WE4",R,a,b,sols,[3*math.cos(math.radians(s))+2*math.sin(math.radians(s)) for s in sols])
xs=[math.pi/2,11*math.pi/6]; print("WE5",[math.sin(x)+math.sqrt(3)*math.cos(x) for x in xs])
print("Q1",Rcos(2,3))
print("Q2",math.hypot(6,8),D(math.atan(8/6)))
al=D(math.atan(12/5)); print("Q3 alpha",al,"max at",al+90,"min at",al+270, 7+13,7-13)
al=D(math.atan(3/4)); s=D(math.asin(0.4)); sols=sorted([(s-al)%360,(180-s-al)%360]); print("Q4",sols,[4*math.sin(math.radians(t))+3*math.cos(math.radians(t)) for t in sols])
xs=[math.pi/12,17*math.pi/12]; print("Q5",[math.sqrt(2)*math.cos(x)-math.sqrt(2)*math.sin(x) for x in xs])

import math
from sympy import nsolve, symbols, log as Ln, exp as Ex, sin as Sn, cos as Cs, Rational, sqrt
x=symbols('x')
f=lambda v:math.log(v)+v-3; print("L19 WE1",f(2),f(3),nsolve(Ln(x)+x-3,x,2.2))
g=lambda v:math.exp(v)+v*v-4; print("WE2",g(1),g(2),g(-2),g(-1),nsolve(Ex(x)+x**2-4,x,1),nsolve(Ex(x)+x**2-4,x,-2))
h=lambda v:v**3-2*v-5; print("WE4",h(2.085),h(2.095),nsolve(x**3-2*x-5,x,2))
q=lambda v:v**3+v-5; print("Q1",q(1),q(2),nsolve(x**3+x-5,x,1.5))
q=lambda v:math.exp(-v)-v; print("Q2",q(0.5),q(0.6))
q=lambda v:2*math.sin(v)-v; print("Q3",q(1.8),q(2.0),nsolve(2*Sn(x)-x,x,1.9))
print("Q4",math.tan(1.5),math.tan(1.7),math.pi/2)
q=lambda v:v**4-3*v-1; r=nsolve(x**4-3*x-1,x,1.5); print("Q5",r,q(1.535),q(1.545))
print("==== L20")
def it(F,x1,n):
    xs=[x1]
    for _ in range(n): xs.append(F(xs[-1]))
    return xs
print("WE1",[round(v,5) for v in it(lambda v:(5-v)**(1/3),1.5,6)])
print("WE2",[round(v,5) for v in it(lambda v:3-math.log(v),2,8)])
print("WE3",[round(v,4) for v in it(lambda v:math.exp(3-v),2.2,6)])
print("WE4",[round(v,5) for v in it(lambda v:2*math.sin(v),1.9,10)])
print("Q1",[round(v,5) for v in it(lambda v:(2*v+7)**(1/3),2,6)],nsolve(x**3-2*x-7,x,2.2))
print("Q2",[round(v,5) for v in it(lambda v:math.exp(-v),0.5,14)])
print("Q3",[round(v,5) for v in it(lambda v:(v*v+2)/5,0,8)],(5-17**.5)/2,[round(v,3) for v in it(lambda v:(v*v+2)/5,5,4)])
print("Q4",[round(v,5) for v in it(lambda v:1+1/v,1,12)],(1+5**.5)/2)
print("Q5",[round(v,4) for v in it(lambda v:math.cos(v),1,20)])

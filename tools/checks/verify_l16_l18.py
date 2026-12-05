from sympy import *
x,k=symbols('x k',real=True)
I=lambda e: integrate(e,x)
chk=lambda e,F: simplify(diff(F,x)-e)
print("L16 WE1",chk(4*exp(2*x)-exp(-x/2),2*exp(2*x)+2*exp(-x/2)))
print("WE2",chk(6/(3*x-2),2*log(3*x-2)),chk(1/(5-2*x),-log(5-2*x)/2))
print("WE3",chk(cos(3*x)-2*sin(x/2)+sec(2*x+1)**2, sin(3*x)/3+4*cos(x/2)+tan(2*x+1)/2))
print("WE4",simplify(integrate(exp(3*x),(x,0,log(2)))))
print("WE5",simplify(integrate(2/(2*x+1),(x,1,4))))
print("WE6",simplify(integrate(sec(2*x)**2,(x,0,pi/6))))
print("Q1",chk(exp(4*x)+3*exp(-2*x),exp(4*x)/4-Rational(3,2)*exp(-2*x)))
print("Q2",chk(5/(2*x+3),Rational(5,2)*log(2*x+3)),chk(4/(1-4*x),-log(1-4*x)))
print("Q3",chk(2*cos(4*x)+sin(3*x-1)+3*sec(3*x)**2,sin(4*x)/2-cos(3*x-1)/3+tan(3*x)))
print("Q4",nsimplify(integrate(sin(2*x)+cos(x),(x,0,pi/4))))
print("Q5",solve(log(3*k-4)-log(2)-log(4),k))
print("==== L17")
print("WE1",simplify(chk(sin(x)**2,x/2-sin(2*x)/4)),"WE2",simplify(chk(cos(2*x)**2,x/2+sin(4*x)/8)),"WE3",simplify(chk(tan(3*x)**2,tan(3*x)/3-x)))
print("WE4",simplify(chk((sin(x)+cos(x))**2,x-cos(2*x)/2)),"WE5",integrate(sin(x)*cos(x),(x,0,pi/4)),"WE6",simplify(integrate(tan(x)**2,(x,0,pi/4))),"cos2",integrate(cos(x)**2,(x,0,pi/2)))
print("Q1",simplify(chk(cos(x)**2,x/2+sin(2*x)/4)),simplify(chk(sin(3*x)**2,x/2-sin(6*x)/12)))
print("Q2",simplify(chk(1+tan(2*x)**2,tan(2*x)/2)),simplify(chk(3*tan(x)**2,3*tan(x)-3*x)))
print("Q3",simplify(chk((cos(x)-sin(x))**2,x+cos(2*x)/2)))
print("Q4",simplify(integrate(sin(x)**2,(x,0,pi/6))))
print("Q5",simplify(2*sin(x)**2*cos(x)**2-(1-cos(4*x))/4),simplify(integrate(8*sin(x)**2*cos(x)**2,(x,0,pi/8))))
print("==== L18")
import math
def trap(f,a,b,n):
    h=(b-a)/n; ys=[f(a+i*h) for i in range(n+1)]
    return h/2*(ys[0]+ys[-1]+2*sum(ys[1:-1])), ys
def ex(f,a,b): return float(Integral(f(x),(x,a,b)).evalf(15))
for name,f,g,a,b,n in [("WE1",lambda v:math.sqrt(1+v**3),lambda v:sqrt(1+v**3),0,2,4),("WE2",lambda v:math.exp(v*v),lambda v:exp(v**2),0,1,4),
  ("WE3a",lambda v:4/(1+v*v),lambda v:4/(1+v**2),0,1,2),("WE3b",lambda v:4/(1+v*v),lambda v:4/(1+v**2),0,1,4),
  ("Q1",lambda v:math.sqrt(4+v*v),lambda v:sqrt(4+v**2),0,2,4),("Q2",lambda v:math.log(1+v),lambda v:log(1+v),1,3,4),
  ("Q3",lambda v:1/math.cos(v),lambda v:sec(v),0,math.pi/3,2),("Q4",lambda v:math.exp(2*v),lambda v:exp(2*v),0,1,2),("Q5",lambda v:1/(1+v),lambda v:1/(1+v),0,4,4)]:
    T,ys=trap(f,a,b,n); E=ex(g,a,b); print(name,[round(y,4) for y in ys],round(T,4),"exact",round(E,4),"over" if T>E else "under")
print("Q4 err %",(3.4564-(math.e**2-1)/2)/((math.e**2-1)/2)*100)
# concavity checks
for nm,g,a,b in [("sqrt(1+x^3)",sqrt(1+x**3),0,2),("e^x2",exp(x**2),0,1),("sqrt(4+x2)",sqrt(4+x**2),0,2),("ln(1+x)",log(1+x),1,3),("sec",sec(x),0,math.pi/3),("1/(1+x)",1/(1+x),0,4),("4/(1+x2)",4/(1+x**2),0,1)]:
    d2=diff(g,x,2); vals=[float(d2.subs(x,a+(b-a)*k/50)) for k in range(51)]; print(nm,"f''>0" if min(vals)>0 else ("f''<0" if max(vals)<0 else "mixed"))

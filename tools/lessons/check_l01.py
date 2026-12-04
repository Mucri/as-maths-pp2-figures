from sympy import *
x,c,m=symbols('x c m',real=True)
# WE1
assert Abs(sqrt(2)-2).simplify()==2-sqrt(2)
# WE2
print(solve(Eq(Abs(2*x-3),5),x))
# WE3 intercepts
print(solve(Eq(2*Abs(x+1)-4,0),x), (2*Abs(x+1)-4).subs(x,0))
# WE4
print(solve(Eq(Abs(2*x-3),x/3+1),x), solve(Eq(Abs(2*x-3),3*x-2),x), solve(Eq(Abs(2*x-3),x-3),x))
# Practice
print('Q1',Abs(-7),Abs(3-8),simplify(Abs(pi-4)))
print('Q2',solve(Eq(Abs(3*x+6),9),x), Abs(3*0+6))
print('Q3 vertex', solve(5-2*x,x), Abs(5))
print('Q4',solve(Eq(Abs(x-4),x/2),x))
# Q5: |2x+3| = 2x + c exactly one solution; test numerically
import numpy as np
def nsol(cv):
    s=set()
    # right arm x>=-1.5: 2x+3=2x+c -> only if c==3
    if cv==3: return 'inf'
    xl=-(cv+3)/4
    if xl< -1.5: s.add(xl)
    return len(s)
print('Q5',[ (cv,nsol(cv)) for cv in [-5,0,2.9,3,3.1,10]])

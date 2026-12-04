import sys; sys.path.insert(0,'/home/claude/work')
from longdiv import *
OUT='/home/claude/as-maths-pp2-figures/p2-lesson03-polynomial-division/'
print(longdiv(2*x**3 + x**2 - 13*x + 6, x - 2, OUT+'fig3-1-linear-divisor.png'))
print(longdiv(x**4 - 3*x**2 + 2*x + 5, x + 2, OUT+'fig3-2-missing-power.png'))
print(longdiv(x**4 + 2*x**3 - 2*x**2 + x + 3, x**2 + x - 1, OUT+'fig3-3-quadratic-divisor.png'))

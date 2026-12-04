"""Draw an algebraic long-division layout (to scale with computed steps) as an SVG figure."""
import sys; sys.path.insert(0,'/home/claude/work')
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY, FONT
from sympy import symbols, Poly, div
x = symbols('x')
M = '−'
def term(c, k, first=False):
    """return (sign, body_svg) for coefficient c of x^k"""
    sign = '' if (first and c >= 0) else ('+ ' if c >= 0 else M + ' ')
    if first and c < 0: sign = M
    a = abs(c)
    coef = '' if (a == 1 and k > 0) else str(a)
    if k == 0: body = str(a)
    elif k == 1: body = coef + 'x'
    else: body = coef + 'x<tspan baseline-shift="super" font-size="18">%d</tspan>' % k
    return sign + body
def poly_row(f, coeffs, deg, X, y, color=NAVY, first_bold=False, show_zero=True, size=27):
    """coeffs: dict power->coef. Writes terms right-aligned in power columns."""
    started = False
    for k in range(deg, -1, -1):
        if k not in coeffs: continue
        c = coeffs[k]
        if c == 0 and not show_zero: continue
        s = term(c, k, first=not started)
        started = True
        f.add('<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" font-weight="bold" fill="%s" text-anchor="end">%s</text>' % (X(k), y, FONT, size, color, s.replace('<tspan', '<tspan').replace('&', '&amp;') if False else s))
def longdiv(dividend, divisor, path, colw=86):
    P = Poly(dividend, x); D = Poly(divisor, x)
    n, m = P.degree(), D.degree()
    full = {k: 0 for k in range(n + 1)}
    for (k,), c in P.terms(): full[k] = int(c)
    q, r = div(dividend, divisor, x)
    Q = Poly(q, x)
    left = 30 + 16 * len(str(divisor).replace('**2','2').replace(' ',''))
    X = lambda k: left + 40 + (n - k + 1) * colw - 10
    rowh = 56
    steps = []
    cur = dict(full)
    for kq in range(n - m, -1, -1):
        lead = cur.get(kq + m, 0)
        cq = lead // int(D.LC()) if lead % int(D.LC()) == 0 else None
        cq = int(Q.coeff_monomial(x**kq))
        prod = {}
        for (kd,), cd in D.terms(): prod[kd + kq] = int(cd) * cq
        newcur = dict(cur)
        for k, v in prod.items(): newcur[k] = newcur.get(k, 0) - v
        top = kq + m
        newcur.pop(top, None)
        steps.append((prod, {k: v for k, v in newcur.items() if k <= top - 1}, top))
        cur = {k: v for k, v in newcur.items() if k < top}
    H = 40 + rowh * (2 + 2 * len(steps)) + 30
    W = X(0) + 30
    f = Fig(int(W), int(H))
    y0 = 50
    # quotient
    qc = {k: int(Q.coeff_monomial(x**k)) for k in range(n - m, -1, -1) if int(Q.coeff_monomial(x**k)) != 0}
    poly_row(f, qc, max(qc), X, y0, BLUE)
    # bar and divisor
    yb = y0 + 14
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.5"/>' % (left + 30, yb, W - 15, yb, NAVY))
    f.add('<path d="M%.1f,%.1f q14,22 0,44" fill="none" stroke="%s" stroke-width="2.5"/>' % (left + 30, yb, NAVY))
    dc = {k: int(D.coeff_monomial(x**k)) for k in range(m, -1, -1)}
    dX = lambda k: left + 10 - k * 0 
    # divisor text
    ds = []
    started = False
    for k in range(m, -1, -1):
        c = dc[k]
        if c == 0: continue
        ds.append(term(c, k, first=not started)); started = True
    f.add('<text x="%.1f" y="%.1f" font-family="%s" font-size="27" font-weight="bold" fill="%s" text-anchor="end">%s</text>' % (left + 20, yb + 30, FONT, ORANGE, ' '.join(ds)))
    y = yb + 30
    poly_row(f, full, n, X, y, NAVY)
    for prod, rem, top in steps:
        y += rowh
        poly_row(f, {k: v for k, v in prod.items()}, top, X, y, GREY)
        f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (X(top) - colw + 10, y + 12, X(min(prod)) + 5, y + 12, NAVY))
        y += rowh
        col = RED if top - 1 < m else NAVY
        if rem:
            poly_row(f, rem, max(rem), X, y, col)
        else:
            f.add('<text x="%.1f" y="%.1f" font-family="%s" font-size="27" font-weight="bold" fill="%s" text-anchor="end">0</text>' % (X(0), y, FONT, RED))
    f.save(path)
    return q, r

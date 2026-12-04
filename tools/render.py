"""Render lessons: python3 render.py 1 2 3 ... -> out/<file>.html and checks."""
import sys, importlib, html as H
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/work/lessons')
from builder import videos, asc, check
from videos import V

FILES = {1: "2-1-lesson-01-modulus-function.html", 2: "2-1-lesson-02-modulus-equations-inequalities.html",
         3: "2-1-lesson-03-polynomial-division.html", 4: "2-1-lesson-04-factor-remainder-theorems.html",
         5: "2-2-lesson-05-logarithms-laws.html", 6: "2-2-lesson-06-ex-lnx-exponential-equations.html",
         7: "2-2-lesson-07-linear-form.html", 8: "2-3-lesson-08-sec-cosec-cot.html",
         9: "2-3-lesson-09-sec2-cosec2-identities.html", 10: "2-3-lesson-10-compound-angle-formulae.html",
         11: "2-3-lesson-11-double-angle-formulae.html", 12: "2-3-lesson-12-r-form.html",
         13: "2-4-lesson-13-derivatives-exp-ln-trig.html", 14: "2-4-lesson-14-product-quotient-rules.html",
         15: "2-4-lesson-15-parametric-implicit.html", 16: "2-5-lesson-16-integrating-exp-reciprocal-trig.html",
         17: "2-5-lesson-17-integration-trig-identities.html", 18: "2-5-lesson-18-trapezium-rule.html",
         19: "2-6-lesson-19-locating-roots.html", 20: "2-6-lesson-20-iterative-methods.html"}
LAST_OF_TOPIC = {4, 7, 12, 15, 18, 20}

import os
os.makedirs('/home/claude/work/out', exist_ok=True)
for a in sys.argv[1:]:
    n = int(a)
    mod = importlib.import_module("l%02d" % n)
    vl = []
    for v in V[n]:
        v = dict(v); v["title_html"] = H.escape(v["title"]); vl.append(v)
    out = mod.HTML.replace("__VIDEOS__", asc(videos(vl)))
    path = '/home/claude/work/out/' + FILES[n]
    open(path, 'w').write(out)
    errs = check(out, expect_key_terms=(n in LAST_OF_TOPIC))
    print(n, FILES[n], len(out), "OK" if not errs else errs)

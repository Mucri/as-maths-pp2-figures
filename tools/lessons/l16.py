import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 16
FOLD = "p2-lesson16-integrating-exp-reciprocal-trig"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 16.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.5 Integration", num="2.5", page="25",
    rows=[("extend the idea of &lsquo;reverse differentiation&rsquo; to include the integration of e<sup>ax + b</sup>, 1/(ax + b), sin(ax + b), cos(ax + b) and sec<sup>2</sup>(ax + b)",
           "Knowledge of the general method of integration by substitution is not required.")],
    extra_note="This lesson covers the first bullet of Section 2.5. Using trigonometrical identities to integrate is Lesson 17, and the trapezium rule is Lesson 18.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["integration as the reverse of differentiation, the constant of integration, definite integrals and areas (Paper 1, Section 1.8)",
        "the derivatives of e<sup>x</sup>, ln x, sin x, cos x and tan x, with the chain rule (Lesson 13)",
        "the laws of logarithms (Lesson 5)",
        "radian measure and exact trigonometric values (Paper 1, Sections 1.4 and 1.5)"]))

intro = card(h2("Introduction") +
    p("In Paper 1 you integrated powers of x by reversing differentiation. Lesson 13 gave you the derivatives of e<sup>x</sup>, ln x, sin x, cos x and tan x. Reverse each of those, and you can integrate five new families of functions.") +
    p("There is one important gap that this lesson fills. The power rule ∫ x<sup>n</sup> dx = x<sup>n + 1</sup>/(n + 1) fails when n = −1, because it would divide by zero. The integral of 1/x is a logarithm: ∫ (1/x) dx = ln |x| + c.") +
    p("Every result in this lesson comes from one idea: if d/dx F(ax + b) = a f(ax + b), then ∫ f(ax + b) dx = (1/a) F(ax + b) + c. You divide by a because differentiating would multiply by a."))

s1 = card(h2("1. Integrating Exponentials") +
    formula("∫ e<sup>x</sup> dx = e<sup>x</sup> + c &nbsp;&nbsp;&nbsp; ∫ e<sup>ax + b</sup> dx = (1/a) e<sup>ax + b</sup> + c",
            "∫ e<sup>x</sup> dx is in the MF19 formula list (page 45). The (ax + b) form is not printed: it comes from reversing the chain rule.") +
    worked(1, p("Find ∫ (4e<sup>2x</sup> − e<sup>−x/2</sup>) dx."),
           p("∫ 4e<sup>2x</sup> dx = 4 × ½ e<sup>2x</sup> = 2e<sup>2x</sup>.") +
           p("∫ e<sup>−x/2</sup> dx = (1/(−½)) e<sup>−x/2</sup> = −2e<sup>−x/2</sup>, so subtracting it gives +2e<sup>−x/2</sup>.") +
           p("<strong>2e<sup>2x</sup> + 2e<sup>−x/2</sup> + c</strong>.") +
           p("Check by differentiating: 4e<sup>2x</sup> + 2(−½)e<sup>−x/2</sup> = 4e<sup>2x</sup> − e<sup>−x/2</sup>.", "color:#4A5568;")))

s2 = card(h2("2. Integrating 1/(ax + b)") +
    formula("∫ (1/x) dx = ln |x| + c &nbsp;&nbsp;&nbsp; ∫ 1/(ax + b) dx = (1/a) ln |ax + b| + c",
            "∫ (1/x) dx = ln |x| is in MF19 (page 45); the (ax + b) form is not. The modulus is needed because ln is only defined for positive numbers.") +
    p("If ax + b is positive throughout the interval you are working in, the modulus signs can be dropped.") +
    worked(2, p("Find (a) ∫ 6/(3x − 2) dx, (b) ∫ 1/(5 − 2x) dx."),
           p("(a) 6 × ⅓ ln |3x − 2| = <strong>2 ln |3x − 2| + c</strong>.") +
           p("(b) Here a = −2: (1/(−2)) ln |5 − 2x| = <strong>−½ ln |5 − 2x| + c</strong>.") +
           p("Check (b): d/dx (−½ ln(5 − 2x)) = −½ × (−2)/(5 − 2x) = 1/(5 − 2x).", "color:#4A5568;")) +
    note("Take care", "Only 1/(linear) integrates to a logarithm at this level. ∫ 1/(2x + 1)<sup>2</sup> dx is a power: (2x + 1)<sup>−1</sup>/(−1 × 2) + c = −1/(2(2x + 1)) + c."))

s3 = card(h2("3. Integrating sin, cos and sec<sup>2</sup>") +
    formula("∫ cos(ax + b) dx = (1/a) sin(ax + b) + c &nbsp;&nbsp; ∫ sin(ax + b) dx = −(1/a) cos(ax + b) + c &nbsp;&nbsp; ∫ sec<sup>2</sup>(ax + b) dx = (1/a) tan(ax + b) + c",
            "∫ sin x, ∫ cos x and ∫ sec<sup>2</sup>x are in MF19 (page 45). x must be in radians.") +
    p("Watch the signs: the integral of sin is −cos, because the derivative of cos is −sin.") +
    worked(3, p("Find ∫ (cos 3x − 2 sin(½x) + sec<sup>2</sup>(2x + 1)) dx."),
           p("∫ cos 3x dx = ⅓ sin 3x.") +
           p("∫ 2 sin(½x) dx = 2 × (−2 cos(½x)) = −4 cos(½x), so subtracting it gives +4 cos(½x).") +
           p("∫ sec<sup>2</sup>(2x + 1) dx = ½ tan(2x + 1).") +
           p("<strong>⅓ sin 3x + 4 cos(½x) + ½ tan(2x + 1) + c</strong>.")))

s4 = card(h2("4. Definite Integrals and Areas") +
    p("Evaluate exactly as in Paper 1: [F(x)] from a to b = F(b) − F(a). Exact answers often involve ln, e or surds; use the laws of logarithms to tidy them.") +
    worked(4, p("Find the exact value of ∫<sub>0</sub><sup>ln 2</sup> e<sup>3x</sup> dx."),
           p("[⅓ e<sup>3x</sup>] from 0 to ln 2 = ⅓(e<sup>3 ln 2</sup> − e<sup>0</sup>) = ⅓(e<sup>ln 8</sup> − 1) = ⅓(8 − 1) = <strong>7/3</strong>.")) +
    worked(5, p("Find the exact area of the region bounded by y = 2/(2x + 1), the x-axis and the lines x = 1 and x = 4."),
           p("2x + 1 &gt; 0 on the interval, so no modulus is needed: ∫<sub>1</sub><sup>4</sup> 2/(2x + 1) dx = [ln(2x + 1)] from 1 to 4.") +
           p("= ln 9 − ln 3 = ln(9/3) = <strong>ln 3</strong> ≈ 1.10.")) +
    fig("fig16-1-area-ln3.png", 1, "The region under y = 2/(2x + 1) between x = 1 and x = 4, drawn from the equation. Its area is exactly ln 3.",
        "Graph of the decreasing curve y = 2 over (2x + 1) with the region under it between x = 1 and x = 4 shaded, labelled area = ln 3, about 1.10.") +
    worked(6, p("Find the exact value of ∫<sub>0</sub><sup>π/6</sup> sec<sup>2</sup>(2x) dx."),
           p("[½ tan 2x] from 0 to π/6 = ½ tan(π/3) − ½ tan 0 = <strong>√3/2</strong>.") +
           p("sec<sup>2</sup>(2x) has an asymptote at x = π/4, so the integral only makes sense on intervals that stop before it, as here.", "color:#4A5568;")) +
    fig("fig16-2-area-sec2.png", 2, "The area under y = sec<sup>2</sup>(2x) from 0 to π/6, drawn from the equation, is √3/2. The curve has an asymptote at x = π/4.",
        "Graph of y = sec squared 2x rising from 1 at x = 0, with the region from 0 to pi over 6 shaded and labelled area = root 3 over 2, and a dashed asymptote at x = pi over 4."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;∫ e<sup>4x</sup> dx = 4e<sup>4x</sup> + c.&rdquo;",
     "That is the derivative. Integrating divides by the coefficient of x: ∫ e<sup>4x</sup> dx = ¼e<sup>4x</sup> + c. Check by differentiating your answer."),
    ("&ldquo;∫ 1/(3x + 1) dx = ln |3x + 1| + c.&rdquo;",
     "Differentiating ln |3x + 1| gives 3/(3x + 1), three times too big. The correct answer is ⅓ ln |3x + 1| + c.")])

apps = applications([
    ("Population and finance", "If something grows at a rate proportional to e<sup>kt</sup>, integrating gives the total growth over a time interval, such as the total interest earned under continuous compounding."),
    ("Physics", "The work done by a gas expanding from volume V<sub>1</sub> to V<sub>2</sub> at constant temperature is ∫ k/V dV = k ln(V<sub>2</sub>/V<sub>1</sub>), a direct use of ∫ 1/x dx = ln x."),
    ("Electricity", "Integrating a current I = I<sub>0</sub> sin ωt over time gives the charge that has flowed. Over a full cycle the positive and negative parts cancel."),
    ("Medicine", "If a drug leaves the body at a rate proportional to e<sup>−kt</sup>, the integral of the concentration over time (the area under the curve) measures the total exposure to the drug.")])

summ = summary([
    "<strong>∫ e<sup>ax + b</sup> dx = (1/a)e<sup>ax + b</sup> + c</strong>.",
    "<strong>∫ 1/(ax + b) dx = (1/a) ln |ax + b| + c</strong>; this fills the gap in the power rule at n = −1.",
    "<strong>∫ cos(ax + b) dx = (1/a) sin(ax + b) + c</strong>, <strong>∫ sin(ax + b) dx = −(1/a) cos(ax + b) + c</strong>, <strong>∫ sec<sup>2</sup>(ax + b) dx = (1/a) tan(ax + b) + c</strong>.",
    "MF19 (page 45) gives these with a = 1, b = 0 only; dividing by a is up to you.",
    "Always check an indefinite integral by differentiating it.",
    "For definite integrals, simplify with the laws of logarithms and exact trigonometric values."])

prac = practice([
    (p("Find ∫ (e<sup>4x</sup> + 3e<sup>−2x</sup>) dx."),
     "¼e<sup>4x</sup> − (3/2)e<sup>−2x</sup> + c"),
    (p("Find (a) ∫ 5/(2x + 3) dx, (b) ∫ 4/(1 − 4x) dx."),
     "(a) (5/2) ln |2x + 3| + c &nbsp; (b) −ln |1 − 4x| + c"),
    (p("Find ∫ (2 cos 4x + sin(3x − 1) + 3 sec<sup>2</sup>3x) dx."),
     "½ sin 4x − ⅓ cos(3x − 1) + tan 3x + c"),
    (p("Find the exact value of ∫<sub>0</sub><sup>π/4</sup> (sin 2x + cos x) dx."),
     "[−½ cos 2x + sin x] from 0 to π/4 = ½ + √2/2"),
    (p("It is given that ∫<sub>2</sub><sup>k</sup> 3/(3x − 4) dx = ln 4, where k &gt; 2. Find the value of k."),
     "ln(3k − 4) − ln 2 = ln 4, so 3k − 4 = 8 and k = 4")])

book = bookrefs([
    dict(section="Chapter 5 Integration: &ldquo;Integrals involving the exponential function&rdquo; and &ldquo;Integrals involving the natural logarithm function&rdquo;", pages="117&ndash;120",
         examples="Example 5.1 (page 117); Examples 5.2&ndash;5.3 (page 118); Example 5.4 (page 120)",
         keypoints="Chapter 5 Key Points 2&ndash;3 (page 135)", exercise="Exercise 5A (pages 120&ndash;122)"),
    dict(section="Chapter 5: &ldquo;Integrals involving trigonometrical functions&rdquo;", pages="124",
         examples="Examples 5.5&ndash;5.6 (page 124)", keypoints="Chapter 5 Key Point 4 (page 135)",
         exercise="Exercise 5B, questions 1&ndash;2 (page 126)")])
res = resources(book, "2.5", "25")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 17: Integration Using Trigonometric Identities",
                     "You will use the double-angle formulae and sec<sup>2</sup>x ≡ 1 + tan<sup>2</sup>x to integrate sin<sup>2</sup>x, cos<sup>2</sup>2x, tan<sup>2</sup>x and similar functions.")]
HTML = lesson(N, "Integrating Exponential, Reciprocal and Trigonometric Functions", "Topic 2.5: Integration &middot; Lesson 16", parts)

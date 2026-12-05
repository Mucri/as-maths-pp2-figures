import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 15
FOLD = "p2-lesson15-parametric-implicit"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 15.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.4 Differentiation", num="2.4", page="24",
    rows=[("find and use the first derivative of a function which is defined parametrically or implicitly",
           "e.g. x = t − e<sup>2t</sup>, y = t + e<sup>2t</sup>.<br />e.g. x<sup>2</sup> + y<sup>2</sup> = xy + 7.<br />Including use in problems involving tangents and normals.")],
    extra_note="This lesson covers the third bullet of Section 2.4 and works both syllabus examples. It completes Section 2.4.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the chain rule, and equations of tangents and normals (Paper 1, Sections 1.3 and 1.7)",
        "the derivatives of e<sup>x</sup>, ln x, sin x, cos x and tan x (Lesson 13)",
        "the product rule (Lesson 14)",
        "solving simultaneous equations, one linear and one quadratic (Paper 1, Section 1.1)"]))

intro = card(h2("Introduction") +
    p("Not every curve is given as y = f(x). Some are described by a <strong>parameter</strong>: both x and y are given in terms of a third variable, often t for time, as in x = t − e<sup>2t</sup>, y = t + e<sup>2t</sup>. Others are given by an equation linking x and y that cannot easily be rearranged, such as x<sup>2</sup> + y<sup>2</sup> = xy + 7. These are <strong>implicit</strong> equations.") +
    p("In both cases you can still find dy/dx, and then use it exactly as before: for gradients, tangents, normals and stationary points. This lesson shows the two methods."))

s1 = card(h2("1. Parametric Differentiation") +
    formula("If x = f(t) and y = g(t), then dy/dx = (dy/dt) ÷ (dx/dt)",
            "In MF19 (page 44). It comes from the chain rule. The answer is in terms of t.") +
    p("Differentiate x and y separately with respect to t, then divide. To find the gradient at a point, first find the value of t at that point.") +
    worked(1, p("A curve has parametric equations x = t − e<sup>2t</sup>, y = t + e<sup>2t</sup>. Find dy/dx in terms of t, and the equation of the tangent at the point where t = 0."),
           p("dx/dt = 1 − 2e<sup>2t</sup> and dy/dt = 1 + 2e<sup>2t</sup>, so <strong>dy/dx = (1 + 2e<sup>2t</sup>)/(1 − 2e<sup>2t</sup>)</strong>.") +
           p("At t = 0: x = 0 − 1 = −1, y = 0 + 1 = 1, and dy/dx = 3/(−1) = −3.") +
           p("Tangent: y − 1 = −3(x + 1), so <strong>y = −3x − 2</strong>.")) +
    fig("fig15-1-parametric-tangent.png", 1, "The curve x = t − e<sup>2t</sup>, y = t + e<sup>2t</sup>, plotted from its parametric equations for −3 ≤ t ≤ 0.6, with the tangent y = −3x − 2 at the point (−1, 1) where t = 0.",
        "A curve shaped like a sideways U opening to the left, passing through points labelled t = minus 2, t = minus 1, t = 0 at (minus 1, 1) and t = 0.5, with a dashed tangent line of gradient minus 3 at (minus 1, 1)."))

s2 = card(h2("2. Tangents, Normals and Stationary Points") +
    p("A stationary point needs dy/dx = 0, so dy/dt = 0 (with dx/dt ≠ 0). For a normal, use the gradient −1 ÷ (dy/dx).") +
    worked(2, p("A curve has parametric equations x = 2 cos θ, y = 3 sin θ. Find the equation of the normal at the point where θ = π/4."),
           p("dx/dθ = −2 sin θ and dy/dθ = 3 cos θ, so dy/dx = −3 cos θ/(2 sin θ) = −(3/2) cot θ.") +
           p("At θ = π/4: the point is (√2, 3√2/2) and dy/dx = −3/2, so the normal has gradient 2/3.") +
           p("y − 3√2/2 = (2/3)(x − √2), which gives <strong>y = (2/3)x + 5√2/6</strong>.") +
           p("Check: 3√2/2 − (2/3)√2 = 9√2/6 − 4√2/6 = 5√2/6.", "color:#4A5568;")) +
    worked(3, p("A curve has parametric equations x = t<sup>2</sup>, y = t<sup>3</sup> − 3t. Find the coordinates of its stationary points."),
           p("dy/dt = 3t<sup>2</sup> − 3 = 0 gives t = ±1; dx/dt = 2t ≠ 0 at these values.") +
           p("t = 1: (1, −2). &nbsp; t = −1: (1, 2). The stationary points are <strong>(1, −2) and (1, 2)</strong>.")))

s3 = card(h2("3. Implicit Differentiation") +
    p("Differentiate every term of the equation with respect to x, treating y as a function of x. A term in y alone is differentiated by the chain rule; a term containing both x and y needs the product rule.") +
    table(["Term", "Derivative with respect to x"], [
        ["y<sup>2</sup>", "2y (dy/dx)"],
        ["y<sup>3</sup>", "3y<sup>2</sup> (dy/dx)"],
        ["xy", "y + x (dy/dx)"],
        ["e<sup>y</sup>", "e<sup>y</sup> (dy/dx)"],
        ["sin y", "cos y (dy/dx)"]]) +
    p("Then collect the dy/dx terms on one side and factorise. Implicit differentiation is <strong>not</strong> in MF19: practise the method.") +
    worked(4, p("A curve has equation x<sup>2</sup> + y<sup>2</sup> = xy + 7. (a) Find dy/dx in terms of x and y. (b) Find the equation of the tangent at the point (1, 3)."),
           p("(a) 2x + 2y (dy/dx) = y + x (dy/dx). So (2y − x)(dy/dx) = y − 2x, giving <strong>dy/dx = (y − 2x)/(2y − x)</strong>.") +
           p("(b) Check the point is on the curve: 1 + 9 = 3 + 7. At (1, 3), dy/dx = (3 − 2)/(6 − 1) = 1/5.") +
           p("Tangent: y − 3 = (1/5)(x − 1), so <strong>x − 5y + 14 = 0</strong>.")))

s4 = card(h2("4. Points Where the Tangent Is Horizontal") +
    p("For an implicit curve, dy/dx = 0 when the numerator is 0. This gives a relation between x and y; solve it simultaneously with the equation of the curve.") +
    worked(5, p("Find the exact coordinates of the points on x<sup>2</sup> + y<sup>2</sup> = xy + 7 at which the tangent is parallel to the x-axis."),
           p("From Worked Example 4, dy/dx = 0 when y − 2x = 0, so y = 2x.") +
           p("Substitute: x<sup>2</sup> + 4x<sup>2</sup> = 2x<sup>2</sup> + 7, so 3x<sup>2</sup> = 7 and x = ±√21/3.") +
           p("The points are <strong>(√21/3, 2√21/3) and (−√21/3, −2√21/3)</strong>.") +
           p("At these points 2y − x = 3x ≠ 0, so dy/dx is defined and equal to 0.", "color:#4A5568;")) +
    fig("fig15-2-implicit-curve.png", 2, "The curve x<sup>2</sup> + y<sup>2</sup> = xy + 7, plotted from its equation, is a tilted ellipse. The tangent at (1, 3) has gradient 1/5, and the tangents at (±√21/3, ±2√21/3) are horizontal.",
        "A tilted ellipse centred at the origin, with a dashed tangent line through (1, 3) and two green points at the top and bottom of the ellipse where the tangent is horizontal."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;For parametric equations, dy/dx = (dx/dt) ÷ (dy/dt).&rdquo;",
     "It is the other way round: dy/dx = (dy/dt) ÷ (dx/dt). The y-derivative goes on top, just as y is on top in dy/dx."),
    ("&ldquo;The derivative of y<sup>2</sup> with respect to x is 2y.&rdquo;",
     "y depends on x, so by the chain rule d/dx (y<sup>2</sup>) = 2y (dy/dx). Forgetting dy/dx is the most common error in implicit differentiation.")])

apps = applications([
    ("Motion", "A ball's path is often given by x = ut cos α, y = ut sin α − ½gt<sup>2</sup>. Parametric differentiation gives the direction of travel at any time t."),
    ("Engineering", "A point on the rim of a rolling wheel traces a cycloid, x = r(θ − sin θ), y = r(1 − cos θ). Its gradient explains why the point is momentarily at rest when it touches the road."),
    ("Economics", "An indifference curve such as xy = k links two quantities implicitly. Implicit differentiation gives the rate at which one good can replace the other."),
    ("Design", "Computer fonts and car body panels are drawn with parametric curves. Their tangent directions, from dy/dx = (dy/dt)/(dx/dt), make the joins between pieces smooth.")])

summ = summary([
    "<strong>Parametric:</strong> dy/dx = (dy/dt) ÷ (dx/dt) (in MF19); find t at the point first.",
    "Stationary points of a parametric curve: dy/dt = 0 with dx/dt ≠ 0.",
    "<strong>Implicit:</strong> differentiate every term with respect to x; y<sup>n</sup> gives ny<sup>n − 1</sup>(dy/dx) and xy gives y + x(dy/dx).",
    "Collect the dy/dx terms and factorise; implicit differentiation is not in MF19.",
    "For horizontal tangents on an implicit curve, set the numerator of dy/dx to zero and solve with the curve's equation.",
    "Tangents and normals then follow from y − y<sub>1</sub> = m(x − x<sub>1</sub>)."])

kt = key_terms("2.4: Differentiation", [
    ["Derivative", "dy/dx, the rate of change of y with respect to x, equal to the gradient of the tangent."],
    ["Chain rule", "dy/dx = (dy/du)(du/dx), used to differentiate composite functions such as e<sup>3x</sup> or sin<sup>2</sup>x."],
    ["Product rule", "d/dx (uv) = v(du/dx) + u(dv/dx)."],
    ["Quotient rule", "d/dx (u/v) = (v(du/dx) − u(dv/dx))/v<sup>2</sup>."],
    ["Parameter", "A third variable, such as t or θ, in terms of which both x and y are given."],
    ["Parametric differentiation", "dy/dx = (dy/dt) ÷ (dx/dt)."],
    ["Implicit equation", "An equation linking x and y that is not written in the form y = f(x), such as x<sup>2</sup> + y<sup>2</sup> = xy + 7."],
    ["Stationary point", "A point where dy/dx = 0; it may be a maximum, a minimum or a point of inflexion."]])

prac = practice([
    (p("A curve has parametric equations x = 3t<sup>2</sup>, y = 2t<sup>3</sup>. Find dy/dx in terms of t, and the equation of the tangent at the point where t = 2."),
     "dy/dx = t; at (12, 16) the tangent is y = 2x − 8"),
    (p("A curve has parametric equations x = e<sup>t</sup> + 1, y = e<sup>2t</sup>. Find the equation of the normal at the point where t = 0."),
     "dy/dx = 2e<sup>t</sup>; at (2, 1) the normal is y = −½x + 2"),
    (p("A curve has parametric equations x = θ − sin θ, y = 1 − cos θ. Find the gradient of the curve at the point where θ = π/2."),
     "dy/dx = sin θ/(1 − cos θ) = 1"),
    (p("A curve has equation x<sup>2</sup> + 3xy + y<sup>2</sup> = 11. Show that (1, 2) lies on the curve and find the gradient there."),
     "1 + 6 + 4 = 11; dy/dx = −(2x + 3y)/(3x + 2y) = −8/7"),
    (p("Find the coordinates of the points on x<sup>2</sup> − xy + y<sup>2</sup> = 12 at which the tangent is parallel to the x-axis."),
     "dy/dx = (y − 2x)/(2y − x) = 0 gives y = 2x: (2, 4) and (−2, −4)")])

book = bookrefs([
    dict(section="Chapter 4 Differentiation: &ldquo;Parametric equations&rdquo; and &ldquo;Parametric differentiation&rdquo;", pages="104&ndash;111",
         examples="Examples 4.19&ndash;4.20 (page 106); Example 4.21 (page 107); Example 4.22 (page 108); Example 4.23 (page 109); Example 4.24 (page 111)",
         keypoints="Chapter 4 Key Points 10&ndash;12 (page 116)", exercise="Exercise 4E (pages 112&ndash;115)"),
    dict(section="Chapter 4: &ldquo;Differentiating functions defined implicitly&rdquo;", pages="97&ndash;102",
         examples="Examples 4.15&ndash;4.16 (page 98); Example 4.17 (page 99); Example 4.18 (page 100)",
         keypoints="Chapter 4 Key Point 9 (page 116)", exercise="Exercise 4D (pages 102&ndash;103)")])
res = resources(book, "2.4", "24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, kt, prac, res, end_badge(N),
         coming_next("Topic 2.4 Quiz: Differentiation",
                     "Test yourself on the derivatives of e<sup>x</sup>, ln x and the trigonometric functions, the product and quotient rules, and parametric and implicit differentiation before you start integration.")]
HTML = lesson(N, "Parametric and Implicit Differentiation", "Topic 2.4: Differentiation &middot; Lesson 15", parts)

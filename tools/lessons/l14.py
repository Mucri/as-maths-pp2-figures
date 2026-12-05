import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 14
FOLD = "p2-lesson14-product-quotient-rules"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 14.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.4 Differentiation", num="2.4", page="24",
    rows=[("differentiate products and quotients", "e.g. (2x − 4)/(3x + 2), x<sup>2</sup> ln x, x e<sup>1 − x<sup>2</sup></sup>.")],
    extra_note="This lesson covers the second bullet of Section 2.4 and works all three syllabus examples.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the chain rule (Paper 1, Section 1.7)",
        "stationary points and the second derivative (Paper 1, Section 1.7)",
        "the derivatives of e<sup>x</sup>, ln x, sin x, cos x and tan x (Lesson 13)",
        "sec, cosec and cot (Lesson 8)"]))

intro = card(h2("Introduction") +
    p("How do you differentiate y = x<sup>2</sup> ln x? It is tempting to differentiate each factor and multiply: 2x × 1/x = 2. But that is wrong: the gradient at x = e is actually 3e.") +
    p("When a function is a <strong>product</strong> of two simpler functions, or a <strong>quotient</strong> of one by another, you need the product rule or the quotient rule. Both are in the MF19 formula list. Together with the chain rule they let you differentiate almost any function you will meet in Paper 2."))

s1 = card(h2("1. The Product Rule") +
    formula("If y = uv, then dy/dx = v (du/dx) + u (dv/dx)",
            "In MF19 (page 44). In words: differentiate the first and keep the second, plus keep the first and differentiate the second.") +
    p("Set out the four pieces before you put them together: u, du/dx, v and dv/dx. Then factorise the answer where you can, because you usually need to solve dy/dx = 0 next.") +
    worked(1, p("Differentiate y = x<sup>2</sup> ln x."),
           p("u = x<sup>2</sup>, du/dx = 2x; v = ln x, dv/dx = 1/x.") +
           p("dy/dx = 2x ln x + x<sup>2</sup> × 1/x = <strong>2x ln x + x</strong> = x(2 ln x + 1).") +
           p("Check at x = e: e(2 + 1) = 3e, as stated in the introduction.", "color:#4A5568;")) +
    worked(2, p("Differentiate y = x e<sup>1 − x<sup>2</sup></sup>."),
           p("u = x, du/dx = 1; v = e<sup>1 − x<sup>2</sup></sup>, dv/dx = −2x e<sup>1 − x<sup>2</sup></sup> (chain rule).") +
           p("dy/dx = e<sup>1 − x<sup>2</sup></sup> + x(−2x e<sup>1 − x<sup>2</sup></sup>) = <strong>(1 − 2x<sup>2</sup>) e<sup>1 − x<sup>2</sup></sup></strong>.") +
           p("Taking out the common factor e<sup>1 − x<sup>2</sup></sup> shows at once that the stationary points are at x = ±1/√2.", "color:#4A5568;")))

s2 = card(h2("2. The Quotient Rule") +
    formula("If y = u/v, then dy/dx = (v (du/dx) − u (dv/dx))/v<sup>2</sup>",
            "In MF19 (page 44). The order matters: the term with du/dx comes first, and there is a minus sign.") +
    worked(3, p("Differentiate y = (2x − 4)/(3x + 2)."),
           p("u = 2x − 4, du/dx = 2; v = 3x + 2, dv/dx = 3.") +
           p("dy/dx = (2(3x + 2) − 3(2x − 4))/(3x + 2)<sup>2</sup> = (6x + 4 − 6x + 12)/(3x + 2)<sup>2</sup> = <strong>16/(3x + 2)<sup>2</sup></strong>.") +
           p("The gradient is always positive, so the function is increasing on each side of x = −2/3.", "color:#4A5568;")) +
    worked(4, p("Use the quotient rule to show that d/dx (sec x) = sec x tan x."),
           p("sec x = 1/cos x: u = 1, du/dx = 0; v = cos x, dv/dx = −sin x.") +
           p("dy/dx = (0 × cos x − 1 × (−sin x))/cos<sup>2</sup>x = sin x/cos<sup>2</sup>x = (1/cos x)(sin x/cos x) = <strong>sec x tan x</strong>.") +
           p("The derivatives of sec x, cosec x and cot x are printed in MF19 (page 44), but you may be asked to derive them in this way.", "color:#4A5568;")) +
    note("Product or quotient?", "A quotient u/v can also be written as the product u × v<sup>−1</sup> and differentiated with the product and chain rules. Both methods give the same answer; the quotient rule is usually tidier."))

s3 = card(h2("3. Stationary Points") +
    p("After using either rule, factorise dy/dx fully. An exponential factor such as e<sup>2x</sup> is never zero, so it can be divided out when you solve dy/dx = 0.") +
    worked(5, p("Find the x-coordinate of the stationary point of y = e<sup>2x</sup> sin x for 0 &lt; x &lt; π, giving your answer correct to 3 significant figures."),
           p("dy/dx = 2e<sup>2x</sup> sin x + e<sup>2x</sup> cos x = e<sup>2x</sup>(2 sin x + cos x).") +
           p("e<sup>2x</sup> ≠ 0, so 2 sin x + cos x = 0, giving tan x = −½.") +
           p("tan<sup>−1</sup>(−½) = −0.4636; adding π gives the value in the interval: <strong>x = 2.68</strong> (y = 94.7, a maximum).")) +
    fig("fig14-1-product-maximum.png", 1, "y = e<sup>2x</sup> sin x for 0 ≤ x ≤ π, drawn from its equation. The only stationary point in the interval is a maximum at x = 2.68.",
        "Graph of y = e to the 2x times sin x from 0 to pi, rising slowly then steeply to a maximum of about 94.7 at x = 2.68, then falling to 0 at pi.") +
    worked(6, p("Find the exact coordinates of the stationary point of y = (ln x)/x and determine its nature."),
           p("u = ln x, du/dx = 1/x; v = x, dv/dx = 1. dy/dx = (x × 1/x − ln x × 1)/x<sup>2</sup> = (1 − ln x)/x<sup>2</sup>.") +
           p("dy/dx = 0 when ln x = 1, so x = e and y = 1/e.") +
           p("For x slightly less than e, 1 − ln x &gt; 0; for x slightly more, 1 − ln x &lt; 0. The gradient changes from positive to negative, so <strong>(e, 1/e) is a maximum</strong>.")) +
    fig("fig14-2-quotient-maximum.png", 2, "y = (ln x)/x, drawn from its equation, crosses the x-axis at (1, 0) and has a maximum at (e, 1/e) ≈ (2.72, 0.368).",
        "Graph of y = ln x over x for x from about 0.5 to 10, rising steeply through (1, 0) to a maximum at (e, 1 over e) and then decreasing slowly."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The derivative of uv is (du/dx)(dv/dx).&rdquo;",
     "For y = x<sup>2</sup> ln x that would give 2x × 1/x = 2, but the correct derivative is 2x ln x + x. Use v(du/dx) + u(dv/dx)."),
    ("&ldquo;In the quotient rule the order of the top does not matter.&rdquo;",
     "Swapping the terms changes the sign of the answer. The top is v(du/dx) − u(dv/dx): the derivative of the numerator comes first.")])

apps = applications([
    ("Pharmacology", "After an injection, the amount of drug in the blood is often modelled by A = kt e<sup>−at</sup>. The product rule gives the time of the peak concentration, t = 1/a."),
    ("Economics", "Average cost is total cost divided by output, C(x)/x. The quotient rule shows that average cost is lowest where it equals the marginal cost C′(x)."),
    ("Electronics", "A damped signal such as e<sup>−0.5t</sup> sin 4t is a product. Its rate of change, from the product rule, gives the times of the peaks of the fading signal."),
    ("Optics", "The brightness of light reaching a desk from a lamp at height h is proportional to h/(h<sup>2</sup> + d<sup>2</sup>)<sup>3/2</sup>. The quotient rule gives the best height for the lamp.")])

summ = summary([
    "<strong>Product rule:</strong> d/dx (uv) = v(du/dx) + u(dv/dx).",
    "<strong>Quotient rule:</strong> d/dx (u/v) = (v(du/dx) − u(dv/dx))/v<sup>2</sup>; keep the order.",
    "Both rules are in MF19 (page 44). Write out u, du/dx, v and dv/dx first.",
    "Use the chain rule for each piece where needed.",
    "Factorise dy/dx before solving dy/dx = 0; exponential factors are never zero."])

prac = practice([
    (p("Differentiate (a) x<sup>3</sup>e<sup>2x</sup>, (b) x sin 3x, (c) (x + 1) ln(x + 1)."),
     "(a) x<sup>2</sup>e<sup>2x</sup>(2x + 3) &nbsp; (b) sin 3x + 3x cos 3x &nbsp; (c) ln(x + 1) + 1"),
    (p("Differentiate (a) x/(x<sup>2</sup> + 1), (b) e<sup>x</sup>/(1 + e<sup>x</sup>), (c) cos x/(1 + sin x), simplifying your answers."),
     "(a) (1 − x<sup>2</sup>)/(x<sup>2</sup> + 1)<sup>2</sup> &nbsp; (b) e<sup>x</sup>/(1 + e<sup>x</sup>)<sup>2</sup> &nbsp; (c) −1/(1 + sin x)"),
    (p("Use the quotient rule to show that d/dx (cot x) = −cosec<sup>2</sup>x."),
     "cot x = cos x/sin x: (sin x(−sin x) − cos x cos x)/sin<sup>2</sup>x = −1/sin<sup>2</sup>x = −cosec<sup>2</sup>x"),
    (p("Find the coordinates of the stationary points of y = x<sup>2</sup>e<sup>−x</sup> and determine their nature."),
     "(0, 0) minimum; (2, 4e<sup>−2</sup>) maximum"),
    (p("Find the equation of the normal to y = x ln(2x) at the point where x = ½."),
     "At (½, 0) the gradient is ln 1 + 1 = 1, so the normal is y = −x + ½")])

book = bookrefs([
    dict(section="Chapter 4 Differentiation: &ldquo;The product rule&rdquo; and &ldquo;The quotient rule&rdquo;", pages="78&ndash;82",
         examples="Example 4.1 (page 79); Example 4.2 (page 80); Example 4.3 (page 81); Example 4.4 (page 82)",
         keypoints="Chapter 4 Key Points 3&ndash;4 (page 116)", exercise="Exercise 4A (pages 82&ndash;85)")])
res = resources(book, "2.4", "24")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 15: Parametric and Implicit Differentiation",
                     "You will find dy/dx for curves given by a parameter, such as x = t − e<sup>2t</sup>, y = t + e<sup>2t</sup>, or by an equation such as x<sup>2</sup> + y<sup>2</sup> = xy + 7, and use it for tangents and normals.")]
HTML = lesson(N, "The Product and Quotient Rules", "Topic 2.4: Differentiation &middot; Lesson 14", parts)

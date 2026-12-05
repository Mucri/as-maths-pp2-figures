import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 13
FOLD = "p2-lesson13-derivatives-exp-ln-trig"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 13.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.4 Differentiation", num="2.4", page="24",
    rows=[("use the derivatives of e<sup>x</sup>, ln x, sin x, cos x, tan x, together with constant multiples, sums, differences and composites", "")],
    extra_note="This lesson covers the first bullet of Section 2.4. Products and quotients are Lesson 14; parametric and implicit differentiation are Lesson 15.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["differentiating x<sup>n</sup>, and the chain rule for composite functions (Paper 1, Section 1.7)",
        "gradients, tangents, normals and stationary points, including the second derivative (Paper 1, Sections 1.7 and 1.8)",
        "radian measure (Paper 1, Section 1.4)",
        "e<sup>x</sup>, ln x and the laws of logarithms (Lessons 5 and 6)"]))

intro = card(h2("Introduction") +
    p("In Paper 1 you differentiated powers of x. Paper 2 adds five new functions: e<sup>x</sup>, ln x, sin x, cos x and tan x. Combined with the chain rule, they let you find gradients and stationary points of curves such as y = e<sup>2x</sup> − 6x or y = 3 ln(2x − 1).") +
    p("Two of the results are remarkable. The gradient of y = e<sup>x</sup> at every point equals its height, so e<sup>x</sup> is its own derivative (Figure 13.1). And the gradient of ln x is simply 1/x.") +
    fig("fig13-1-gradient-of-ex.png", 1, "The curve y = e<sup>x</sup> and its tangents at x = 0 and x = 1, drawn from their equations. At (0, 1) the gradient is 1; at (1, e) it is e. At every point the gradient equals the y-coordinate.",
        "Graph of y = e to the x with the tangent y = x + 1 at the point (0, 1) and the tangent y = e x at the point (1, e)."))

s1 = card(h2("1. Differentiating e<sup>x</sup>") +
    formula("d/dx (e<sup>x</sup>) = e<sup>x</sup> &nbsp;&nbsp;&nbsp; d/dx (e<sup>f(x)</sup>) = f′(x) e<sup>f(x)</sup>",
            "d/dx (e<sup>x</sup>) = e<sup>x</sup> is in the MF19 formula list (page 44). The composite form comes from the chain rule, which is not printed. In particular d/dx (e<sup>ax + b</sup>) = a e<sup>ax + b</sup>.") +
    p("For a composite, keep the exponential exactly as it is and multiply by the derivative of the power.") +
    worked(1, p("Differentiate (a) y = 3e<sup>2x</sup> − e<sup>−x</sup>, (b) y = e<sup>x<sup>2</sup> + 1</sup>."),
           p("(a) dy/dx = 3 × 2e<sup>2x</sup> − (−1)e<sup>−x</sup> = <strong>6e<sup>2x</sup> + e<sup>−x</sup></strong>.") +
           p("(b) The power is x<sup>2</sup> + 1, with derivative 2x: dy/dx = <strong>2x e<sup>x<sup>2</sup> + 1</sup></strong>.") +
           p("Check (b) with u = x<sup>2</sup> + 1: dy/du = e<sup>u</sup> and du/dx = 2x, so dy/dx = 2x e<sup>u</sup>.", "color:#4A5568;")))

s2 = card(h2("2. Differentiating ln x") +
    formula("d/dx (ln x) = 1/x &nbsp;&nbsp;&nbsp; d/dx (ln f(x)) = f′(x)/f(x)",
            "d/dx (ln x) = 1/x is in MF19 (page 44); the composite form comes from the chain rule. In particular d/dx (ln(ax + b)) = a/(ax + b).") +
    p("Before differentiating a logarithm of a product, quotient or power, use the laws of logarithms to split it up. The working is much shorter.") +
    worked(2, p("Differentiate (a) ln(5x − 2), (b) ln(x<sup>3</sup>), (c) ln √(2x + 1), (d) ln((x + 1)/(x − 1))."),
           p("(a) <strong>5/(5x − 2)</strong>.") +
           p("(b) ln(x<sup>3</sup>) = 3 ln x, so the derivative is <strong>3/x</strong>.") +
           p("(c) ln √(2x + 1) = ½ ln(2x + 1), so the derivative is ½ × 2/(2x + 1) = <strong>1/(2x + 1)</strong>.") +
           p("(d) ln(x + 1) − ln(x − 1), so the derivative is <strong>1/(x + 1) − 1/(x − 1)</strong>, which simplifies to −2/(x<sup>2</sup> − 1).") +
           note("Take care", "d/dx (ln 5x) = 5/(5x) = 1/x, because ln 5x = ln 5 + ln x and ln 5 is a constant. The multiplier inside a logarithm disappears.")))

s3 = card(h2("3. Differentiating sin x, cos x and tan x") +
    formula("d/dx (sin x) = cos x &nbsp;&nbsp; d/dx (cos x) = −sin x &nbsp;&nbsp; d/dx (tan x) = sec<sup>2</sup>x",
            "All three are in MF19 (page 44). They are true only when x is in <strong>radians</strong>. With the chain rule: d/dx sin(ax + b) = a cos(ax + b), d/dx cos(ax + b) = −a sin(ax + b), d/dx tan(ax + b) = a sec<sup>2</sup>(ax + b).") +
    p("For a power of a trigonometric function, such as sin<sup>2</sup>x = (sin x)<sup>2</sup>, use the chain rule with u = sin x.") +
    worked(3, p("Differentiate (a) sin 3x, (b) cos(2x − π/3), (c) tan 4x, (d) sin<sup>2</sup>x."),
           p("(a) <strong>3 cos 3x</strong>. &nbsp; (b) <strong>−2 sin(2x − π/3)</strong>. &nbsp; (c) <strong>4 sec<sup>2</sup>4x</strong>.") +
           p("(d) y = u<sup>2</sup> with u = sin x: dy/dx = 2u × cos x = <strong>2 sin x cos x</strong>, which is sin 2x.") +
           p("Check (d): sin<sup>2</sup>x = ½ − ½ cos 2x (Lesson 11), whose derivative is ½ × 2 sin 2x = sin 2x.", "color:#4A5568;")))

s4 = card(h2("4. Tangents and Stationary Points") +
    p("The methods from Paper 1 do not change: gradient from dy/dx, tangent from y − y<sub>1</sub> = m(x − x<sub>1</sub>), stationary points from dy/dx = 0, and their nature from the sign of d<sup>2</sup>y/dx<sup>2</sup>.") +
    worked(4, p("Find the exact coordinates of the stationary point of y = e<sup>2x</sup> − 6x and determine its nature."),
           p("dy/dx = 2e<sup>2x</sup> − 6 = 0 gives e<sup>2x</sup> = 3, so x = ½ ln 3.") +
           p("y = e<sup>ln 3</sup> − 6(½ ln 3) = 3 − 3 ln 3.") +
           p("d<sup>2</sup>y/dx<sup>2</sup> = 4e<sup>2x</sup> = 12 &gt; 0, so the point <strong>(½ ln 3, 3 − 3 ln 3)</strong> is a <strong>minimum</strong>.")) +
    fig("fig13-2-stationary-point.png", 2, "y = e<sup>2x</sup> − 6x, drawn from its equation, has a single minimum at (½ ln 3, 3 − 3 ln 3) ≈ (0.549, −0.296).",
        "Graph of y = e to the 2x minus 6x, a U-shaped curve with its minimum just below the x-axis at about (0.549, minus 0.296).") +
    worked(5, p("Find the equation of the tangent to y = 3 ln(2x − 1) at the point where x = 1."),
           p("At x = 1, y = 3 ln 1 = 0. dy/dx = 3 × 2/(2x − 1) = 6/(2x − 1), which is 6 at x = 1.") +
           p("Tangent: y − 0 = 6(x − 1), so <strong>y = 6x − 6</strong>.")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;d/dx (e<sup>3x</sup>) = 3x e<sup>3x − 1</sup>.&rdquo;",
     "The power rule is only for x<sup>n</sup> with a constant n. For an exponential, keep e<sup>3x</sup> unchanged and multiply by the derivative of the power: 3e<sup>3x</sup>."),
    ("&ldquo;d/dx (sin x) = cos x works in degrees too.&rdquo;",
     "The derivatives of sin, cos and tan are only correct in radians. In calculus questions, always work in radians unless told otherwise.")])

apps = applications([
    ("Medicine", "The amount of a drug in the blood is often modelled by A = A<sub>0</sub>e<sup>−kt</sup>. Its rate of change, −kA<sub>0</sub>e<sup>−kt</sup>, tells doctors how quickly the dose is being cleared."),
    ("Finance", "Money growing with continuous interest at rate r is P e<sup>rt</sup>. Differentiating gives rP e<sup>rt</sup>: the rate of growth is always r times the current amount."),
    ("Sound and sensors", "Decibels and pH are logarithmic scales. The derivative 1/x of ln x shows why each extra unit of the scale needs a bigger and bigger change in the quantity."),
    ("Oscillations", "A mass on a spring has position x = A sin ωt. Its velocity is Aω cos ωt and its acceleration −Aω<sup>2</sup> sin ωt, found by differentiating twice.")])

summ = summary([
    "<strong>d/dx (e<sup>x</sup>) = e<sup>x</sup></strong> and <strong>d/dx (e<sup>f(x)</sup>) = f′(x)e<sup>f(x)</sup></strong>.",
    "<strong>d/dx (ln x) = 1/x</strong> and <strong>d/dx (ln f(x)) = f′(x)/f(x)</strong>; split logarithms with the laws of logs first.",
    "<strong>sin x → cos x, cos x → −sin x, tan x → sec<sup>2</sup>x</strong>, with x in radians.",
    "For (ax + b) inside any of these, multiply by a.",
    "The basic derivatives are in MF19 (page 44); the chain rule is not.",
    "Tangents, normals and stationary points work exactly as in Paper 1."])

prac = practice([
    (p("Differentiate (a) 4e<sup>3x</sup>, (b) 5e<sup>1 − 2x</sup>, (c) e<sup>x<sup>3</sup></sup>."),
     "(a) 12e<sup>3x</sup> &nbsp; (b) −10e<sup>1 − 2x</sup> &nbsp; (c) 3x<sup>2</sup>e<sup>x<sup>3</sup></sup>"),
    (p("Differentiate (a) ln(3x + 4), (b) ln(x<sup>5</sup>), (c) ln(1/(2x − 1))."),
     "(a) 3/(3x + 4) &nbsp; (b) 5/x &nbsp; (c) −2/(2x − 1)"),
    (p("Differentiate (a) 3 sin 2x, (b) cos(5x + 1), (c) tan(½x), (d) cos<sup>3</sup>x."),
     "(a) 6 cos 2x &nbsp; (b) −5 sin(5x + 1) &nbsp; (c) ½ sec<sup>2</sup>(½x) &nbsp; (d) −3 cos<sup>2</sup>x sin x"),
    (p("Find the exact coordinates of the stationary point of y = 4x − e<sup>2x</sup> and determine its nature."),
     "(½ ln 2, 2 ln 2 − 2), a maximum (d<sup>2</sup>y/dx<sup>2</sup> = −8 &lt; 0)"),
    (p("Find the equation of the tangent to y = tan 2x at the point where x = π/8."),
     "y = 4x + 1 − π/2")])

book = bookrefs([
    dict(section="Chapter 4 Differentiation: &ldquo;Differentiating natural logarithms and exponentials&rdquo;", pages="85&ndash;89",
         examples="Examples 4.5&ndash;4.6 (page 86); Examples 4.7&ndash;4.8 (page 87); Examples 4.9&ndash;4.10 (page 88)",
         keypoints="Chapter 4 Key Points 6&ndash;7 (page 116)", exercise="Exercise 4B (pages 89&ndash;91)"),
    dict(section="Chapter 4: &ldquo;Differentiating trigonometrical functions&rdquo;", pages="92&ndash;96",
         examples="Examples 4.11&ndash;4.12 (page 94); Examples 4.13&ndash;4.14 (page 95)",
         keypoints="Chapter 4 Key Point 8 (page 116)", exercise="Exercise 4C (pages 96&ndash;97)")])
res = resources(book, "2.4", "24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 14: The Product and Quotient Rules",
                     "You will differentiate products such as x<sup>2</sup> ln x and quotients such as (2x − 4)/(3x + 2), and combine both rules with the chain rule.")]
HTML = lesson(N, "Derivatives of Exponential, Logarithmic and Trigonometric Functions", "Topic 2.4: Differentiation &middot; Lesson 13", parts)

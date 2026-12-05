import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 17
FOLD = "p2-lesson17-integration-trig-identities"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 17.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.5 Integration", num="2.5", page="25",
    rows=[("use trigonometrical relationships in carrying out integration", "e.g. use of double-angle formulae to integrate sin<sup>2</sup>x or cos<sup>2</sup>(2x).")],
    extra_note="This lesson covers the second bullet of Section 2.5 and works both syllabus examples.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the double-angle formulae, and cos<sup>2</sup>x ≡ ½(1 + cos 2x), sin<sup>2</sup>x ≡ ½(1 − cos 2x) (Lesson 11)",
        "sec<sup>2</sup>x ≡ 1 + tan<sup>2</sup>x (Lesson 9)",
        "integrating sin(ax + b), cos(ax + b) and sec<sup>2</sup>(ax + b) (Lesson 16)",
        "exact values of sin, cos and tan in radians (Paper 1, Sections 1.4 and 1.5)"]))

intro = card(h2("Introduction") +
    p("Lesson 16 gave you the integrals of sin, cos and sec<sup>2</sup>. But what about sin<sup>2</sup>x, tan<sup>2</sup>x or sin x cos x? None of these is in the list, and none can be integrated by simply reversing a derivative you know.") +
    p("The trick is to use an identity to rewrite the function as something you <em>can</em> integrate. The double-angle formulae remove squares of sin and cos; the identity sec<sup>2</sup>x ≡ 1 + tan<sup>2</sup>x turns tan<sup>2</sup>x into sec<sup>2</sup>x − 1. This is the reason the identities of Lessons 9 and 11 matter so much in calculus."))

s1 = card(h2("1. sin<sup>2</sup>x and cos<sup>2</sup>x") +
    formula("sin<sup>2</sup>x ≡ ½(1 − cos 2x) &nbsp;&nbsp;&nbsp; cos<sup>2</sup>x ≡ ½(1 + cos 2x)",
            "Not printed in MF19 in this form: rearrange cos 2x ≡ 1 − 2 sin<sup>2</sup>x ≡ 2 cos<sup>2</sup>x − 1, which is on page 44.") +
    worked(1, p("Find ∫ sin<sup>2</sup>x dx."),
           p("∫ ½(1 − cos 2x) dx = ½(x − ½ sin 2x) + c = <strong>½x − ¼ sin 2x + c</strong>.") +
           p("Check: d/dx (½x − ¼ sin 2x) = ½ − ½ cos 2x = sin<sup>2</sup>x.", "color:#4A5568;")) +
    worked(2, p("Find ∫ cos<sup>2</sup>(2x) dx."),
           p("Double the angle: cos<sup>2</sup>(2x) = ½(1 + cos 4x).") +
           p("∫ ½(1 + cos 4x) dx = ½(x + ¼ sin 4x) + c = <strong>½x + ⅛ sin 4x + c</strong>.")) +
    fig("fig17-1-area-cos-squared.png", 1, "y = cos<sup>2</sup>x, drawn from its equation, oscillates about y = ½. The shaded area from 0 to π/2 is π/4, exactly half of the 1 by π/2 rectangle.",
        "Graph of y = cos squared x from 0 to pi, with a dashed line at y = one half and the region under the curve from 0 to pi over 2 shaded and labelled area = pi over 4.") +
    p("Figure 17.1 shows why ∫<sub>0</sub><sup>π/2</sup> cos<sup>2</sup>x dx = [½x + ¼ sin 2x] from 0 to π/2 = π/4: the curve is symmetrical about y = ½, so it fills exactly half of the rectangle."))

s2 = card(h2("2. tan<sup>2</sup>x") +
    formula("tan<sup>2</sup>x ≡ sec<sup>2</sup>x − 1 &nbsp; ⇒ &nbsp; ∫ tan<sup>2</sup>x dx = tan x − x + c",
            "The identity 1 + tan<sup>2</sup>x ≡ sec<sup>2</sup>x is in MF19 (page 44); the integral is not.") +
    worked(3, p("Find ∫ tan<sup>2</sup>(3x) dx."),
           p("∫ (sec<sup>2</sup>3x − 1) dx = <strong>⅓ tan 3x − x + c</strong>.")) +
    worked(4, p("Find the exact area of the region under y = tan<sup>2</sup>x between x = 0 and x = π/4."),
           p("[tan x − x] from 0 to π/4 = (1 − π/4) − 0 = <strong>1 − π/4</strong> ≈ 0.215.")) +
    fig("fig17-2-area-tan-squared.png", 2, "The region under y = tan<sup>2</sup>x from 0 to π/4, drawn from the equation, has area 1 − π/4 ≈ 0.215.",
        "Graph of y = tan squared x rising from the origin, with the region from 0 to pi over 4 shaded and labelled area = 1 minus pi over 4, about 0.215."))

s3 = card(h2("3. Products and Other Rearrangements") +
    p("Look for an identity that turns the integrand into a sum of terms you know. Common ones:") +
    table(["Integrand", "Rewrite as"], [
        ["sin x cos x", "½ sin 2x"],
        ["(sin x + cos x)<sup>2</sup>", "1 + sin 2x"],
        ["(cos x − sin x)<sup>2</sup>", "1 − sin 2x"],
        ["cos<sup>2</sup>x − sin<sup>2</sup>x", "cos 2x"],
        ["sin<sup>2</sup>x cos<sup>2</sup>x", "¼ sin<sup>2</sup>2x = ⅛(1 − cos 4x)"]]) +
    worked(5, p("Find ∫ (sin x + cos x)<sup>2</sup> dx."),
           p("Expand: sin<sup>2</sup>x + 2 sin x cos x + cos<sup>2</sup>x = 1 + sin 2x.") +
           p("∫ (1 + sin 2x) dx = <strong>x − ½ cos 2x + c</strong>.")) +
    worked(6, p("Find the exact value of ∫<sub>0</sub><sup>π/4</sup> sin x cos x dx."),
           p("sin x cos x = ½ sin 2x, so the integral is [−¼ cos 2x] from 0 to π/4.") +
           p("= −¼ cos(π/2) + ¼ cos 0 = 0 + ¼ = <strong>¼</strong>.")) +
    note("Take care", "There is more than one correct indefinite answer. For example, ∫ sin x cos x dx can be written as −¼ cos 2x + c or as ½ sin<sup>2</sup>x + c. They differ only by a constant, so both are right; a definite integral gives the same number either way."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;∫ sin<sup>2</sup>x dx = ⅓ sin<sup>3</sup>x + c.&rdquo;",
     "Differentiating ⅓ sin<sup>3</sup>x gives sin<sup>2</sup>x cos x, not sin<sup>2</sup>x. The power rule does not work on a function of x like this; use sin<sup>2</sup>x = ½(1 − cos 2x)."),
    ("&ldquo;cos<sup>2</sup>(2x) = ½(1 + cos 2x).&rdquo;",
     "The angle doubles: cos<sup>2</sup>A = ½(1 + cos 2A) with A = 2x gives ½(1 + cos 4x).")])

apps = applications([
    ("Electrical power", "The average power of an AC supply comes from integrating sin<sup>2</sup>ωt over a cycle. The answer, half the peak, is why mains voltage is quoted as a root-mean-square value."),
    ("Sound", "The energy carried by a sound wave is proportional to the integral of the square of its displacement, a sin<sup>2</sup> or cos<sup>2</sup> integral over one period."),
    ("Engineering", "The moment of inertia of a rotating part, which controls how hard it is to spin up, often involves integrals of sin<sup>2</sup>θ or cos<sup>2</sup>θ around a circle."),
    ("Optics", "The light passing through two polarising filters varies as cos<sup>2</sup>θ. Integrating it over all angles gives the average transmitted brightness: one half.")])

summ = summary([
    "Squares of sin and cos: use <strong>sin<sup>2</sup>x ≡ ½(1 − cos 2x)</strong> and <strong>cos<sup>2</sup>x ≡ ½(1 + cos 2x)</strong>, doubling the angle each time.",
    "<strong>tan<sup>2</sup>x ≡ sec<sup>2</sup>x − 1</strong>, so ∫ tan<sup>2</sup>x dx = tan x − x + c.",
    "Products: sin x cos x = ½ sin 2x; expand brackets and look for sin<sup>2</sup> + cos<sup>2</sup> = 1.",
    "These rearrangements are not in MF19; derive them from the formulae on page 44.",
    "Check indefinite integrals by differentiating; different-looking answers may differ only by a constant."])

prac = practice([
    (p("Find (a) ∫ cos<sup>2</sup>x dx, (b) ∫ sin<sup>2</sup>(3x) dx."),
     "(a) ½x + ¼ sin 2x + c &nbsp; (b) ½x − (1/12) sin 6x + c"),
    (p("Find (a) ∫ (1 + tan<sup>2</sup>2x) dx, (b) ∫ 3 tan<sup>2</sup>x dx."),
     "(a) ½ tan 2x + c &nbsp; (b) 3 tan x − 3x + c"),
    (p("Find ∫ (cos x − sin x)<sup>2</sup> dx."),
     "∫ (1 − sin 2x) dx = x + ½ cos 2x + c"),
    (p("Find the exact value of ∫<sub>0</sub><sup>π/6</sup> sin<sup>2</sup>x dx."),
     "π/12 − √3/8"),
    (p("(a) Show that 2 sin<sup>2</sup>x cos<sup>2</sup>x ≡ ¼(1 − cos 4x). (b) Hence find the exact value of ∫<sub>0</sub><sup>π/8</sup> 8 sin<sup>2</sup>x cos<sup>2</sup>x dx."),
     "(a) 2 sin<sup>2</sup>x cos<sup>2</sup>x = ½ sin<sup>2</sup>2x = ¼(1 − cos 4x) &nbsp; (b) [x − ¼ sin 4x] from 0 to π/8 = π/8 − ¼")])

book = bookrefs([
    dict(section="Chapter 5 Integration: &ldquo;Using trigonometrical identities in integration&rdquo;", pages="125&ndash;126",
         examples="Examples 5.7&ndash;5.8 (page 125)", keypoints="Chapter 3 Key Point 4 (page 77) for the identities",
         exercise="Exercise 5B, questions 3&ndash;9 (pages 126&ndash;127)")])
res = resources(book, "2.5", "25")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 18: The Trapezium Rule",
                     "You will estimate definite integrals that cannot be found exactly, using trapezia, and decide from a sketch whether the estimate is too big or too small.")]
HTML = lesson(N, "Integration Using Trigonometric Identities", "Topic 2.5: Integration &middot; Lesson 17", parts)

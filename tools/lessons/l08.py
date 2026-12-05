import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 8
FOLD = "p2-lesson08-sec-cosec-cot"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 8.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.3 Trigonometry", num="2.3", page="24",
    rows=[("understand the relationship of the secant, cosecant and cotangent functions to cosine, sine and tangent, and use properties and graphs of all six trigonometric functions for angles of any magnitude", "")],
    extra_note="This lesson covers the first bullet of Section 2.3. The second bullet, on trigonometrical identities, is covered in Lessons 9 to 12.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the graphs of y = sin x, y = cos x and y = tan x in degrees and radians (Paper 1, Section 1.5)",
        "the exact values of sin, cos and tan of 30°, 45° and 60°, and related angles (Paper 1, Section 1.5)",
        "finding all solutions of a simple trigonometric equation in a given interval (Paper 1, Section 1.5)",
        "radian measure (Paper 1, Section 1.4)"]))

intro = card(h2("Introduction") +
    p("You already know three trigonometric functions: sine, cosine and tangent. Each has a <strong>reciprocal</strong>: one divided by it. These are the secant, cosecant and cotangent, written sec, cosec and cot.") +
    p("They are not new ideas so much as new names, but they make many formulae shorter, and they appear throughout the rest of Paper 2: in identities (Lesson 9), and in differentiation and integration later in the course.") +
    p("In this lesson you will learn the definitions, find exact values, sketch the three new graphs from the graphs you know, and solve equations by turning each reciprocal function back into sin, cos or tan."))

s1 = card(h2("1. Definitions and Exact Values") +
    formula("sec θ = 1/cos θ &nbsp;&nbsp; cosec θ = 1/sin θ &nbsp;&nbsp; cot θ = 1/tan θ = cos θ/sin θ",
            "Each is undefined where the function in its denominator is zero. These definitions are not in the MF19 formula list: learn them. (MF19 does list tan θ ≡ sin θ/cos θ and the identities in Lesson 9.)") +
    p("A way to remember the pairs: look at the <strong>third</strong> letter. se<strong>c</strong> goes with <strong>c</strong>os, co<strong>s</strong>ec goes with <strong>s</strong>in, co<strong>t</strong> goes with <strong>t</strong>an.") +
    p("A reciprocal has the same sign as the original, so the quadrant rules for sin, cos and tan carry over: for example sec θ is negative wherever cos θ is negative (90° &lt; θ &lt; 270°).") +
    table(["θ", "30° (π/6)", "45° (π/4)", "60° (π/3)"], [
        ["sec θ", "2/√3 = 2√3/3", "√2", "2"],
        ["cosec θ", "2", "√2", "2/√3 = 2√3/3"],
        ["cot θ", "√3", "1", "1/√3 = √3/3"]]) +
    worked(1, p("Without a calculator, find the exact values of (a) sec 315°, (b) cosec 330°, (c) cot(5π/3), (d) sec(5π/4)."),
           p("(a) cos 315° = cos 45° = √2/2 (fourth quadrant, cos positive), so sec 315° = 2/√2 = <strong>√2</strong>.") +
           p("(b) sin 330° = −sin 30° = −½, so cosec 330° = <strong>−2</strong>.") +
           p("(c) 5π/3 is in the fourth quadrant, where tan is negative: tan(5π/3) = −√3, so cot(5π/3) = −1/√3 = <strong>−√3/3</strong>.") +
           p("(d) cos(5π/4) = −√2/2 (third quadrant), so sec(5π/4) = <strong>−√2</strong>.")))

s2 = card(h2("2. The Graphs of sec, cosec and cot") +
    p("Each graph is drawn from the graph of the function it is the reciprocal of. Where cos x = ±1, sec x = ±1 too; where cos x is small, sec x is large; and where cos x = 0, sec x has a vertical <strong>asymptote</strong>.") +
    fig("fig8-1-sec-graph.png", 1, "y = sec x (solid) drawn from y = cos x (dashed) for −10° ≤ x ≤ 370°. Asymptotes at x = 90° and 270°, where cos x = 0. Minimum points (0°, 1) and (360°, 1); maximum point (180°, −1).",
        "Graph of y = sec x with the dashed curve y = cos x and vertical asymptotes at 90 and 270 degrees. The U-shaped branches touch y = 1 at 0 and 360 degrees, and the inverted branch touches y = minus 1 at 180 degrees.") +
    fig("fig8-2-cosec-graph.png", 2, "y = cosec x (solid) drawn from y = sin x (dashed). Asymptotes at x = 0°, 180° and 360°, where sin x = 0. Minimum point (90°, 1); maximum point (270°, −1).",
        "Graph of y = cosec x with the dashed curve y = sin x and vertical asymptotes at 0, 180 and 360 degrees. Branches touch y = 1 at 90 degrees and y = minus 1 at 270 degrees.") +
    fig("fig8-3-cot-graph.png", 3, "y = cot x (solid) and y = tan x (dashed). cot x has asymptotes at x = 0°, 180° and 360°, where sin x = 0 (and tan x = 0), and crosses the x-axis at 90° and 270°, where tan x has its asymptotes.",
        "Graph of y = cot x, decreasing between asymptotes at 0, 180 and 360 degrees and crossing the x-axis at 90 and 270 degrees, with the dashed curve y = tan x.") +
    table(["Graph", "Asymptotes", "Range; period"], [
        ["y = sec x", "x = 90°, 270°, … (where cos x = 0)", "y ≤ −1 or y ≥ 1; 360° (2π)"],
        ["y = cosec x", "x = 0°, 180°, 360°, … (where sin x = 0)", "y ≤ −1 or y ≥ 1; 360° (2π)"],
        ["y = cot x", "x = 0°, 180°, 360°, … (where sin x = 0)", "all real y; 180° (π)"]]) +
    p("sec x is an even function, sec(−x) = sec x, so its graph is symmetrical about the y-axis, like cos x. cosec x and cot x are odd functions: cosec(−x) = −cosec x and cot(−x) = −cot x.") +
    note("Take care", "Because |cos x| ≤ 1, <strong>|sec x| ≥ 1</strong> for every x, and the same is true of cosec x. So an equation such as sec x = 0.5 has no solutions at all."))

s3 = card(h2("3. Solving Equations") +
    p("Turn each reciprocal function back into sin, cos or tan, solve in the usual way, and then check that every angle is in the required interval. For example, sec θ = 2 means cos θ = ½.") +
    worked(2, p("Solve sec x = −2.5 for 0° ≤ x ≤ 360°, giving answers correct to 1 decimal place."),
           p("cos x = 1/(−2.5) = −0.4. The calculator gives cos<sup>−1</sup>(−0.4) = 113.578…°.") +
           p("cos is also negative in the third quadrant: x = 360° − 113.578…° = 246.42…°.") +
           p("<strong>x = 113.6° or x = 246.4°</strong>. Figure 8.4 shows the line y = −2.5 meeting y = sec x exactly twice in this interval.")) +
    fig("fig8-4-sec-equation.png", 4, "The line y = −2.5 meets the middle branch of y = sec x twice between 0° and 360°, at 113.6° and 246.4°. A horizontal line between y = −1 and y = 1 would not meet the graph at all.",
        "Graph of y = sec x from 0 to 360 degrees with the horizontal line y = minus 2.5 crossing the middle branch at 113.6 and 246.4 degrees.") +
    worked(3, p("Solve 3 cot 2x = 4 for 0° ≤ x ≤ 360°, giving answers correct to 1 decimal place."),
           p("cot 2x = 4/3, so tan 2x = 3/4. Since 0° ≤ x ≤ 360°, the interval for 2x is <strong>0° ≤ 2x ≤ 720°</strong>.") +
           p("tan<sup>−1</sup>(0.75) = 36.87°. tan has period 180°, so 2x = 36.87°, 216.87°, 396.87°, 576.87°.") +
           p("Halve each: <strong>x = 18.4°, 108.4°, 198.4°, 288.4°</strong>.") +
           p("Check: cot(2 × 108.4°) = cot 216.87° = 1/0.75 = 4/3.", "color:#4A5568;")) +
    worked(4, p("Solve 2 cosec θ = 5 for 0 ≤ θ ≤ 2π, giving answers in radians correct to 3 significant figures."),
           p("cosec θ = 2.5, so sin θ = 0.4. The calculator (in radian mode) gives sin<sup>−1</sup>(0.4) = 0.4115.") +
           p("sin is also positive in the second quadrant: θ = π − 0.4115 = 2.730.") +
           p("<strong>θ = 0.412 or θ = 2.73</strong>.")) +
    note("Take care", "For an equation in 2x, change the interval to one for 2x <strong>before</strong> you solve, then halve every angle. Solving only in 0° to 360° and then halving loses half of the solutions."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;sec x is the same as cos<sup>−1</sup> x.&rdquo;",
     "sec x = 1/cos x is a number; cos<sup>−1</sup> x is an angle (the inverse function). For example sec 60° = 2, but cos<sup>−1</sup>(0.5) = 60°."),
    ("&ldquo;sec x = 0.5 gives cos x = 2, so the calculator will find x.&rdquo;",
     "|cos x| ≤ 1, so cos x = 2 is impossible and sec x = 0.5 has no solutions. The range of sec x and cosec x is y ≤ −1 or y ≥ 1.")])

apps = applications([
    ("Building and roofing", "A roof rafter rising at angle θ over a horizontal run of r metres has length r sec θ. A 4 m run at 35° needs a rafter of 4 sec 35° ≈ 4.88 m."),
    ("Astronomy", "Starlight reaching a telescope at angle z from the vertical passes through roughly sec z times as much air as light from directly overhead, so observers correct their brightness readings using sec z."),
    ("Optics", "A ray crossing a glass sheet of thickness t at angle r to the normal travels a distance t sec r inside the glass. This matters in the design of lenses and fibre-optic cables."),
    ("Surveying slopes", "For a slope at angle θ to the horizontal, cot θ is the horizontal distance per metre of height gained. A road at 6° covers cot 6° ≈ 9.5 m horizontally for each metre it climbs.")])

summ = summary([
    "<strong>sec θ = 1/cos θ</strong>, <strong>cosec θ = 1/sin θ</strong>, <strong>cot θ = 1/tan θ = cos θ/sin θ</strong>.",
    "A reciprocal function has the same sign as the original, so the usual quadrant rules apply.",
    "sec x has asymptotes where cos x = 0; cosec x and cot x have asymptotes where sin x = 0.",
    "|sec x| ≥ 1 and |cosec x| ≥ 1 for all x; cot x takes all real values.",
    "sec and cosec have period 360° (2π); cot has period 180° (π).",
    "To solve an equation, rewrite it in terms of sin, cos or tan, adjust the interval for multiple angles, and list every solution."])

prac = practice([
    (p("Without a calculator, find the exact values of (a) cosec 135°, (b) sec 300°, (c) cot 150°, (d) sec(7π/6)."),
     "(a) √2 &nbsp; (b) 2 &nbsp; (c) −√3 &nbsp; (d) −2√3/3"),
    (p("For 0° &lt; x &lt; 360°, state the equations of the asymptotes of y = cosec x and the range of cosec x. How many solutions does cosec x = 0.5 have in this interval?"),
     "Asymptote x = 180° (the graph also approaches x = 0° and x = 360°); y ≤ −1 or y ≥ 1; no solutions"),
    (p("Solve sec x = 4 for 0° ≤ x ≤ 360°, giving answers correct to 1 decimal place."),
     "x = 75.5° or 284.5°"),
    (p("Solve 2 cot θ = −3 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
     "θ = 146.3° or 326.3°"),
    (p("Solve cosec 2x = 3 for 0 ≤ x ≤ π, giving answers in radians correct to 3 significant figures."),
     "x = 0.170 or 1.40")])

book = bookrefs([
    dict(section="Chapter 3 Trigonometry: &ldquo;Reciprocal trigonometrical functions&rdquo;", pages="52&ndash;54",
         examples="Examples 3.1&ndash;3.2 (page 53)", keypoints="Chapter 3 Key Points (page 77)",
         exercise="Exercise 3A, questions 1&ndash;6 (pages 54&ndash;55)")])
res = resources(book, "2.3", "24")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 9: The Identities sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ and cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ",
                     "You will derive two new identities from sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 and use them to simplify expressions, prove identities and solve equations.")]
HTML = lesson(N, "Secant, Cosecant and Cotangent", "Topic 2.3: Trigonometry &middot; Lesson 8", parts)

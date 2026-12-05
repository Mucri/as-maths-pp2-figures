import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 11
FOLD = "p2-lesson11-double-angle-formulae"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 11.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.3 Trigonometry", num="2.3", page="24",
    rows=[("use trigonometrical identities for the simplification and exact evaluation of expressions, and in the course of solving equations, and select an identity or identities appropriate to the context, showing familiarity in particular with the use of<br />&ndash; the formulae for sin 2A, cos 2A and tan 2A",
           "e.g. solving tan θ + cot θ = 4, 2 sec<sup>2</sup>θ − tan θ = 5, 3 cos θ + 2 sin θ = 1.")],
    extra_note="This lesson covers the third of the four identities listed in this bullet. The compound-angle formulae were Lesson 10; the R forms are Lesson 12.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the compound-angle formulae for sin(A + B), cos(A + B) and tan(A + B) (Lesson 10)",
        "the identity sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 (Paper 1, Section 1.5)",
        "solving quadratic equations by factorising (Paper 1, Section 1.1)",
        "finding all solutions of a trigonometric equation in degrees or radians (Paper 1, Sections 1.4 and 1.5)"]))

intro = card(h2("Introduction") +
    p("In Lesson 10 you expanded sin(A + B). What happens if the two angles are the same? Put B = A and you get a formula for sin 2A in terms of sin A and cos A. The same trick gives cos 2A and tan 2A.") +
    p("These <strong>double-angle formulae</strong> are among the most used identities in Paper 2. They turn an equation that mixes 2θ and θ into one in a single angle, they give exact values of expressions such as 2 sin 15° cos 15°, and they let you rewrite sin<sup>2</sup>x and cos<sup>2</sup>x in a form you can integrate (Lesson 17).") +
    p("All three formulae are in the MF19 formula list, but the skill is choosing the right version of cos 2A for the job."))

s1 = card(h2("1. The Double-Angle Formulae") +
    p("Put B = A in the compound-angle formulae:") +
    ul(["sin(A + A) = sin A cos A + cos A sin A, so <strong>sin 2A = 2 sin A cos A</strong>.",
        "cos(A + A) = cos A cos A − sin A sin A, so <strong>cos 2A = cos<sup>2</sup>A − sin<sup>2</sup>A</strong>.",
        "tan(A + A) = (tan A + tan A)/(1 − tan A tan A), so <strong>tan 2A = 2 tan A/(1 − tan<sup>2</sup>A)</strong>."]) +
    formula("sin 2A ≡ 2 sin A cos A") +
    formula("cos 2A ≡ cos<sup>2</sup>A − sin<sup>2</sup>A ≡ 2 cos<sup>2</sup>A − 1 ≡ 1 − 2 sin<sup>2</sup>A") +
    formula("tan 2A ≡ 2 tan A/(1 − tan<sup>2</sup>A)",
            "All three are in the MF19 formula list (page 44). The second and third forms of cos 2A come from replacing sin<sup>2</sup>A by 1 − cos<sup>2</sup>A, or cos<sup>2</sup>A by 1 − sin<sup>2</sup>A.") +
    table(["Use this form of cos 2A", "when"], [
        ["1 − 2 sin<sup>2</sup>A", "the rest of the equation is in sin A"],
        ["2 cos<sup>2</sup>A − 1", "the rest of the equation is in cos A"],
        ["cos<sup>2</sup>A − sin<sup>2</sup>A", "both sin A and cos A appear, or you want to factorise"]]) +
    worked(1, p("It is given that cos A = −5/13 and that A is obtuse. Find the exact values of sin 2A, cos 2A and tan 2A."),
           p("A is obtuse, so sin A is positive: sin A = √(1 − 25/169) = 12/13.") +
           p("sin 2A = 2(12/13)(−5/13) = <strong>−120/169</strong>.") +
           p("cos 2A = 2(−5/13)<sup>2</sup> − 1 = 50/169 − 1 = <strong>−119/169</strong>.") +
           p("tan 2A = sin 2A/cos 2A = (−120/169)/(−119/169) = <strong>120/119</strong>.") +
           p("Check with the tan formula: tan A = −12/5, so 2(−12/5)/(1 − 144/25) = (−24/5)/(−119/25) = 120/119.", "color:#4A5568;")))

s2 = card(h2("2. Exact Values and Simplifying") +
    p("Look for the patterns 2 sin X cos X, cos<sup>2</sup>X − sin<sup>2</sup>X, 1 − 2 sin<sup>2</sup>X and 2 tan X/(1 − tan<sup>2</sup>X) and replace each one by a single function of 2X. To prove an identity, start from the more complicated side and use the form of cos 2A that cancels best.") +
    worked(2, p("(a) Prove that (1 − cos 2x)/sin 2x ≡ tan x. (b) Hence find the exact value of tan 15°."),
           p("(a) Use 1 − cos 2x = 2 sin<sup>2</sup>x (from cos 2x = 1 − 2 sin<sup>2</sup>x) and sin 2x = 2 sin x cos x:") +
           p("(1 − cos 2x)/sin 2x = 2 sin<sup>2</sup>x/(2 sin x cos x) = sin x/cos x = tan x.") +
           p("(b) Put x = 15°: tan 15° = (1 − cos 30°)/sin 30° = (1 − √3/2)/(½) = <strong>2 − √3</strong>.") +
           p("Check: tan 15° ≈ 0.2679 and 2 − √3 ≈ 0.2679.", "color:#4A5568;")) +
    worked(3, p("(a) Show that cos<sup>4</sup>x − sin<sup>4</sup>x ≡ cos 2x. (b) Express sin 3x in terms of sin x."),
           p("(a) Factorise as a difference of two squares: (cos<sup>2</sup>x − sin<sup>2</sup>x)(cos<sup>2</sup>x + sin<sup>2</sup>x) = cos 2x × 1 = cos 2x.") +
           p("(b) sin 3x = sin(2x + x) = sin 2x cos x + cos 2x sin x = 2 sin x cos<sup>2</sup>x + (1 − 2 sin<sup>2</sup>x) sin x.") +
           p("Replace cos<sup>2</sup>x by 1 − sin<sup>2</sup>x: 2 sin x − 2 sin<sup>3</sup>x + sin x − 2 sin<sup>3</sup>x = <strong>3 sin x − 4 sin<sup>3</sup>x</strong>.") +
           p("Check at x = 30°: sin 90° = 1, and 3(½) − 4(⅛) = 1.", "color:#4A5568;")))

s3 = card(h2("3. Solving Equations") +
    p("When an equation contains both 2θ and θ, use a double-angle formula so that every term is in θ. Then either factorise (never divide by a factor that could be zero) or form a quadratic in one function.") +
    worked(4, p("Solve cos 2θ + 5 sin θ = 3 for 0° ≤ θ ≤ 360°."),
           p("The other term is in sin θ, so use cos 2θ = 1 − 2 sin<sup>2</sup>θ: 1 − 2 sin<sup>2</sup>θ + 5 sin θ = 3.") +
           p("Rearrange: 2 sin<sup>2</sup>θ − 5 sin θ + 2 = 0, so (2 sin θ − 1)(sin θ − 2) = 0.") +
           p("sin θ = 2 has no solutions, so sin θ = ½: <strong>θ = 30° or θ = 150°</strong>.") +
           p("Check θ = 150°: cos 300° + 5 sin 150° = 0.5 + 2.5 = 3.", "color:#4A5568;")) +
    worked(5, p("Solve sin 2x = cos x for 0 ≤ x ≤ 2π, giving exact answers."),
           p("2 sin x cos x − cos x = 0, so cos x (2 sin x − 1) = 0.") +
           p("cos x = 0 gives x = π/2, 3π/2. sin x = ½ gives x = π/6, 5π/6.") +
           p("<strong>x = π/6, π/2, 5π/6, 3π/2</strong>.") +
           p("Dividing both sides by cos x would have lost π/2 and 3π/2. Figure 11.1 shows all four intersections.", "color:#4A5568;")) +
    fig("fig11-1-sin2x-cosx.png", 1, "y = sin 2x and y = cos x, drawn from their equations, meet four times between 0 and 2π: at π/6, π/2, 5π/6 and 3π/2.",
        "Graphs of y = sin 2x and y = cos x from 0 to 2 pi, meeting at pi/6, pi/2, 5 pi/6 and 3 pi/2.") +
    worked(6, p("Solve tan 2θ = 3 tan θ for 0° ≤ θ ≤ 180°."),
           p("Let t = tan θ: 2t/(1 − t<sup>2</sup>) = 3t, so 2t = 3t − 3t<sup>3</sup>, giving 3t<sup>3</sup> − t = 0, so t(3t<sup>2</sup> − 1) = 0.") +
           p("t = 0 gives θ = 0°, 180°. t<sup>2</sup> = 1/3 gives tan θ = ±1/√3, so θ = 30°, 150°.") +
           p("<strong>θ = 0°, 30°, 150°, 180°</strong>.") +
           p("Check θ = 30°: tan 60° = √3 and 3 tan 30° = 3/√3 = √3.", "color:#4A5568;")))

s4 = card(h2("4. Rewriting sin<sup>2</sup>x and cos<sup>2</sup>x") +
    p("Rearranging the two single-function forms of cos 2x gives formulae that remove the squares. You will need these to integrate sin<sup>2</sup>x and cos<sup>2</sup>x in Lesson 17.") +
    formula("cos<sup>2</sup>x ≡ ½(1 + cos 2x) &nbsp;&nbsp;&nbsp; sin<sup>2</sup>x ≡ ½(1 − cos 2x)",
            "These rearrangements are not printed in MF19: derive them from cos 2x when you need them.") +
    fig("fig11-2-sin-squared.png", 2, "y = sin<sup>2</sup>x and y = ½ − ½ cos 2x, both drawn from their equations, lie exactly on top of each other: sin<sup>2</sup>x is a cosine wave of period 180° oscillating about ½.",
        "Graph of y = sin squared x from 0 to 360 degrees with the dashed graph of y = one half minus one half cos 2x lying exactly on top of it, oscillating between 0 and 1 about the line y = one half.") +
    p("The same idea works for any angle: for example cos<sup>2</sup>(2x) = ½(1 + cos 4x) and sin<sup>2</sup>(x/2) = ½(1 − cos x).") +
    note("Take care", "Double the angle inside the cosine: sin<sup>2</sup>3x = ½(1 − cos 6x), not ½(1 − cos 3x)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;sin 2A = 2 sin A.&rdquo;",
     "Doubling the angle does not double the sine. With A = 90°, sin 180° = 0 but 2 sin 90° = 2. Use sin 2A = 2 sin A cos A."),
    ("&ldquo;In 3 sin 2θ = 2 sin θ, I can cancel sin θ to get 6 cos θ = 2.&rdquo;",
     "Cancelling sin θ loses every solution of sin θ = 0. Factorise instead: 2 sin θ (3 cos θ − 1) = 0, so sin θ = 0 or cos θ = 1/3.")])

apps = applications([
    ("Sport and projectiles", "A ball launched at speed u and angle θ over level ground travels a distance (u<sup>2</sup>/g) × 2 sin θ cos θ = (u<sup>2</sup>/g) sin 2θ. This is largest when 2θ = 90°, so 45° gives the longest range."),
    ("Electricity", "The power in a resistor carrying an alternating current is proportional to sin<sup>2</sup>ωt = ½(1 − cos 2ωt). Its average value is ½, which is why mains voltages are quoted as root-mean-square values."),
    ("Optics", "When light passes through two polarising filters at angle θ, the intensity that gets through is proportional to cos<sup>2</sup>θ = ½(1 + cos 2θ)."),
    ("Engineering", "The stress on a slanted plane inside a loaded beam involves sin 2θ and cos 2θ. Engineers use the double-angle forms to find the angle at which the stress is greatest.")])

summ = summary([
    "<strong>sin 2A ≡ 2 sin A cos A</strong>, <strong>tan 2A ≡ 2 tan A/(1 − tan<sup>2</sup>A)</strong>.",
    "<strong>cos 2A ≡ cos<sup>2</sup>A − sin<sup>2</sup>A ≡ 2 cos<sup>2</sup>A − 1 ≡ 1 − 2 sin<sup>2</sup>A</strong>: choose the form that matches the rest of the expression.",
    "All three are in MF19; they come from the compound-angle formulae with B = A.",
    "In equations, replace the double angle, then factorise or form a quadratic. Never cancel a factor that could be zero.",
    "cos<sup>2</sup>x ≡ ½(1 + cos 2x) and sin<sup>2</sup>x ≡ ½(1 − cos 2x) remove squares; you will use them to integrate."])

prac = practice([
    (p("It is given that sin A = 3/5 and that A is obtuse. Find the exact values of sin 2A, cos 2A and tan 2A."),
     "sin 2A = −24/25, cos 2A = 7/25, tan 2A = −24/7"),
    (p("Find the exact value of (a) 2 sin 15° cos 15°, (b) cos<sup>2</sup>(π/8) − sin<sup>2</sup>(π/8), (c) 2 tan 22.5°/(1 − tan<sup>2</sup>22.5°)."),
     "(a) ½ &nbsp; (b) √2/2 &nbsp; (c) 1"),
    (p("Solve cos 2x = cos x for 0° ≤ x ≤ 360°."),
     "2 cos<sup>2</sup>x − cos x − 1 = 0, so cos x = 1 or −½: x = 0°, 120°, 240°, 360°"),
    (p("Solve 3 sin 2θ = 2 sin θ for 0° ≤ θ ≤ 360°, giving non-exact answers correct to 1 decimal place."),
     "θ = 0°, 70.5°, 180°, 289.5°, 360°"),
    (p("(a) Show that 4 sin<sup>2</sup>x cos<sup>2</sup>x ≡ ½(1 − cos 4x). (b) Hence solve 8 sin<sup>2</sup>x cos<sup>2</sup>x = 1 for 0° &lt; x &lt; 180°."),
     "(a) 4 sin<sup>2</sup>x cos<sup>2</sup>x = sin<sup>2</sup>2x = ½(1 − cos 4x) &nbsp; (b) cos 4x = 0: x = 22.5°, 67.5°, 112.5°, 157.5°")])

book = bookrefs([
    dict(section="Chapter 3 Trigonometry: &ldquo;Double-angle formulae&rdquo; and &ldquo;Uses of the double-angle formulae&rdquo;", pages="61&ndash;65",
         examples="Example 3.4 (page 63); Example 3.5 (page 64)", keypoints="Chapter 3 Key Point 4 (page 77)",
         exercise="Exercise 3C (pages 65&ndash;66); Exercise 3E, questions 1&ndash;3 (pages 74&ndash;75) for mixed practice")])
res = resources(book, "2.3", "24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 12: The R Forms",
                     "You will write a sin θ + b cos θ as a single sine or cosine, R sin(θ ± α) or R cos(θ ± α), and use it to find maximum and minimum values and to solve equations.")]
HTML = lesson(N, "Double-Angle Formulae", "Topic 2.3: Trigonometry &middot; Lesson 11", parts)

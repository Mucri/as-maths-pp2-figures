import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 10
FOLD = "p2-lesson10-compound-angle-formulae"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 10.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.3 Trigonometry", num="2.3", page="24",
    rows=[("use trigonometrical identities for the simplification and exact evaluation of expressions, and in the course of solving equations, and select an identity or identities appropriate to the context, showing familiarity in particular with the use of<br />&ndash; the expansions of sin(A ± B), cos(A ± B) and tan(A ± B)",
           "e.g. simplifying cos(x − 30°) − √3 sin(x − 60°).")],
    extra_note="This lesson covers the second of the four identities listed in this bullet. sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ and cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ were Lesson 9; the double-angle formulae are Lesson 11 and the R forms are Lesson 12.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the exact values of sin, cos and tan of 30°, 45° and 60°, and related angles (Paper 1, Section 1.5)",
        "the identities tan θ ≡ sin θ/cos θ and sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 (Paper 1, Section 1.5)",
        "finding all solutions of a trigonometric equation in an interval (Paper 1, Section 1.5)",
        "sec, cosec and cot, and the identities of Lesson 9 (Lessons 8 and 9)"]))

intro = card(h2("Introduction") +
    p("Is sin(30° + 60°) equal to sin 30° + sin 60°? The left side is sin 90° = 1; the right side is 0.5 + 0.866 = 1.366. So sine does <strong>not</strong> distribute over addition, and neither do cosine and tangent.") +
    p("The <strong>compound-angle formulae</strong> give the correct expansions of sin(A ± B), cos(A ± B) and tan(A ± B) in terms of the sines, cosines and tangents of A and B. With them you can find exact values such as sin 15° from angles you already know, simplify expressions, and solve equations in which the angle is shifted, such as cos(θ + 30°) = 2 sin θ.") +
    p("These formulae are given in the MF19 formula list, but you must be able to choose the right one, use the signs correctly and apply it quickly."))

s1 = card(h2("1. The Formulae") +
    formula("sin(A ± B) ≡ sin A cos B ± cos A sin B")+
    formula("cos(A ± B) ≡ cos A cos B ∓ sin A sin B")+
    formula("tan(A ± B) ≡ (tan A ± tan B)/(1 ∓ tan A tan B)",
            "All six expansions are in the MF19 formula list (page 44). ∓ means the opposite sign: cos(A + B) has a minus between its terms, and cos(A − B) has a plus.") +
    table(["Expansion", "Sign between the terms"], [
        ["sin(A + B) = sin A cos B + cos A sin B", "same as in the bracket (+)"],
        ["sin(A − B) = sin A cos B − cos A sin B", "same as in the bracket (−)"],
        ["cos(A + B) = cos A cos B − sin A sin B", "<strong>opposite</strong> to the bracket (−)"],
        ["cos(A − B) = cos A cos B + sin A sin B", "<strong>opposite</strong> to the bracket (+)"],
        ["tan(A + B) = (tan A + tan B)/(1 − tan A tan B)", "top: same; bottom: opposite"],
        ["tan(A − B) = (tan A − tan B)/(1 + tan A tan B)", "top: same; bottom: opposite"]]) +
    fig("fig10-1-not-distributive.png", 1, "y = sin(x + 60°) and y = sin x + sin 60°, both drawn from their equations, are different curves. At x = 30° the first gives sin 90° = 1 and the second gives 0.5 + 0.866 = 1.37.",
        "Graphs of y = sin(x + 60 degrees), a sine curve with maximum 1 at 30 degrees, and y = sin x + sin 60 degrees, a sine curve raised by 0.866 with value 1.37 at 30 degrees.") +
    p("A quick check: put B = A in cos(A − B) to get cos 0 = cos<sup>2</sup>A + sin<sup>2</sup>A = 1, which is correct. Put A = B = 45° in cos(A + B) to get cos 90° = ½ − ½ = 0."))

s2 = card(h2("2. Exact Values") +
    p("Write the angle as a sum or difference of 30°, 45°, 60°, 90°, 120°, 135° and so on, then expand.") +
    worked(1, p("Without a calculator, find the exact values of (a) cos 105°, (b) tan 165°."),
           p("(a) cos 105° = cos(60° + 45°) = cos 60° cos 45° − sin 60° sin 45°") +
           p("= (½)(√2/2) − (√3/2)(√2/2) = <strong>(√2 − √6)/4</strong>.") +
           p("(b) tan 165° = tan(135° + 30°) = (tan 135° + tan 30°)/(1 − tan 135° tan 30°) = (−1 + 1/√3)/(1 + 1/√3).") +
           p("Multiply top and bottom by √3: (1 − √3)/(√3 + 1). Multiply top and bottom by (√3 − 1): (1 − √3)(√3 − 1)/2 = (−4 + 2√3)/2 = <strong>√3 − 2</strong>.") +
           p("Check: cos 105° ≈ −0.2588 and (√2 − √6)/4 ≈ −0.2588; tan 165° ≈ −0.2679 and √3 − 2 ≈ −0.2679.", "color:#4A5568;")) +
    worked(2, p("It is given that sin A = 8/17, where A is acute, and cos B = −3/5, where B is obtuse. Find the exact values of sin(A + B), cos(A − B) and tan(A + B)."),
           p("Use sin<sup>2</sup> + cos<sup>2</sup> = 1 and the quadrants: cos A = 15/17 (acute, positive) and sin B = 4/5 (obtuse, sine positive).") +
           p("sin(A + B) = (8/17)(−3/5) + (15/17)(4/5) = (−24 + 60)/85 = <strong>36/85</strong>.") +
           p("cos(A − B) = (15/17)(−3/5) + (8/17)(4/5) = (−45 + 32)/85 = <strong>−13/85</strong>.") +
           p("tan A = 8/15 and tan B = −4/3, so tan(A + B) = (8/15 − 4/3)/(1 + (8/15)(4/3)) = (−4/5)/(77/45) = <strong>−36/77</strong>.") +
           p("Check: cos(A + B) = (−45 − 32)/85 = −77/85, and sin(A + B)/cos(A + B) = (36/85)/(−77/85) = −36/77.", "color:#4A5568;")) +
    note("Take care", "Find the missing sine or cosine from sin<sup>2</sup> + cos<sup>2</sup> = 1 (or a right-angled triangle), then fix its sign from the quadrant before you substitute."))

s3 = card(h2("3. Simplifying Expressions") +
    p("Expand each compound angle, put in the exact values, and collect the sin x terms and the cos x terms. In reverse, recognise a pattern such as sin P cos Q − cos P sin Q and write it as one function, sin(P − Q).") +
    worked(3, p("(a) Express cos(x − 30°) − √3 sin(x − 60°) in the form a cos x + b sin x, giving a and b exactly. (b) Find the exact value of sin 50° cos 20° − cos 50° sin 20°."),
           p("(a) cos(x − 30°) = cos x cos 30° + sin x sin 30° = (√3/2) cos x + ½ sin x.") +
           p("√3 sin(x − 60°) = √3(sin x cos 60° − cos x sin 60°) = (√3/2) sin x − (3/2) cos x.") +
           p("Subtract: ((√3 + 3)/2) cos x + ((1 − √3)/2) sin x, so <strong>a = (3 + √3)/2</strong> and <strong>b = (1 − √3)/2</strong>.") +
           p("(b) This is the pattern of sin(P − Q) with P = 50°, Q = 20°: sin 30° = <strong>½</strong>.") +
           p("Check (a) at x = 69°: both forms give 0.5062 to 4 decimal places.", "color:#4A5568;")))

s4 = card(h2("4. Solving Equations") +
    p("Expand, collect the sin θ terms on one side and the cos θ terms on the other, and divide by cos θ to get an equation in tan θ. This is safe as long as cos θ = 0 is not itself a solution, so check that.") +
    worked(4, p("Solve cos(θ + 30°) = 2 sin θ for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
           p("Expand: (√3/2) cos θ − ½ sin θ = 2 sin θ, so (√3/2) cos θ = (5/2) sin θ.") +
           p("If cos θ were 0, then sin θ would be 0 too, which is impossible; so divide by cos θ: tan θ = √3/5.") +
           p("tan<sup>−1</sup>(√3/5) = 19.1°, and tan has period 180°: <strong>θ = 19.1° or θ = 199.1°</strong>.") +
           p("Check θ = 19.1°: cos 49.1° = 0.655 and 2 sin 19.1° = 0.655.", "color:#4A5568;")) +
    fig("fig10-2-equation.png", 2, "y = cos(θ + 30°) and y = 2 sin θ meet exactly twice between 0° and 360°, at θ = 19.1° and θ = 199.1°, agreeing with Worked Example 4.",
        "Graphs of y = cos(theta + 30 degrees) and y = 2 sin theta from 0 to 360 degrees, crossing at 19.1 and 199.1 degrees.") +
    worked(5, p("It is given that tan(A + B) = 3 and tan A = 2. Find the exact value of tan B."),
           p("Let tan B = t. Then (2 + t)/(1 − 2t) = 3, so 2 + t = 3 − 6t, giving 7t = 1.") +
           p("<strong>tan B = 1/7</strong>.") +
           p("Check: (2 + 1/7)/(1 − 2/7) = (15/7)/(5/7) = 3.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;sin(A + B) = sin A + sin B.&rdquo;",
     "Sine does not distribute over addition. With A = 30° and B = 60°, sin 90° = 1 but sin 30° + sin 60° = 1.37. Use sin A cos B + cos A sin B."),
    ("&ldquo;cos(A + B) = cos A cos B + sin A sin B.&rdquo;",
     "The cosine expansion has the opposite sign: cos(A + B) = cos A cos B − sin A sin B. Check with A = B = 45°: cos 90° must be 0.")])

apps = applications([
    ("Sound and waves", "Two notes of the same frequency but different phases combine into one wave. Expanding sin(ωt + α) as sin ωt cos α + cos ωt sin α is how engineers find the size of the combined wave."),
    ("Alternating current", "Voltage and current in an AC circuit are sine waves out of step by a phase angle φ. The power delivered involves cos φ, which comes from expanding sin(ωt) sin(ωt + φ)."),
    ("Computer graphics", "Rotating a point (x, y) through angle θ gives (x cos θ − y sin θ, x sin θ + y cos θ). These come straight from the expansions of cos(α + θ) and sin(α + θ)."),
    ("Surveying", "If two sightlines make angles A and B with a baseline, the angle between them is A − B, and tan(A − B) can be found from the two measured gradients without finding either angle.")])

summ = summary([
    "<strong>sin(A ± B) ≡ sin A cos B ± cos A sin B</strong>: the sign matches the bracket.",
    "<strong>cos(A ± B) ≡ cos A cos B ∓ sin A sin B</strong>: the sign is opposite to the bracket.",
    "<strong>tan(A ± B) ≡ (tan A ± tan B)/(1 ∓ tan A tan B)</strong>.",
    "All six are in MF19; sin, cos and tan do not distribute over addition.",
    "For exact values, split the angle into known angles; fix signs of missing ratios from the quadrant.",
    "For equations, expand, collect sin and cos terms, and divide by cos θ to get tan θ = k; then find every solution in the interval."])

prac = practice([
    (p("Without a calculator, find the exact values of (a) sin 15°, (b) tan 105°."),
     "(a) (√6 − √2)/4 &nbsp; (b) −2 − √3"),
    (p("Write each expression as a single trigonometric ratio and evaluate it exactly: (a) sin 100° cos 40° − cos 100° sin 40°, (b) (tan 70° − tan 25°)/(1 + tan 70° tan 25°)."),
     "(a) sin 60° = √3/2 &nbsp; (b) tan 45° = 1"),
    (p("It is given that sin A = 5/13, where A is obtuse, and cos B = 4/5, where B is acute. Find the exact values of sin(A − B) and cos(A + B)."),
     "sin(A − B) = 56/65, cos(A + B) = −63/65"),
    (p("(a) Show that sin(x + 60°) − sin(x − 60°) ≡ √3 cos x. (b) Hence solve sin(x + 60°) − sin(x − 60°) = 1 for 0° ≤ x ≤ 360°, giving answers correct to 1 decimal place."),
     "(b) x = 54.7° or 305.3°"),
    (p("Solve 2 cos(θ + 45°) = sin θ for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
     "θ = 30.4° or 210.4° (tan θ = 2 − √2)")])

book = bookrefs([
    dict(section="Chapter 3 Trigonometry: &ldquo;Compound-angle formulae&rdquo; and &ldquo;Uses of the compound-angle formulae&rdquo;", pages="55&ndash;59",
         examples="Example 3.3 (page 59)", keypoints="Chapter 3 Key Points (page 77)",
         exercise="Exercise 3B (pages 59&ndash;61)")])
res = resources(book, "2.3", "24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 11: Double-Angle Formulae",
                     "You will put B = A in the compound-angle formulae to get sin 2A, cos 2A and tan 2A, and use them to solve equations and rewrite sin<sup>2</sup>x and cos<sup>2</sup>x.")]
HTML = lesson(N, "Compound Angle Formulae", "Topic 2.3: Trigonometry &middot; Lesson 10", parts)

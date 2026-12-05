import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 9
FOLD = "p2-lesson09-sec2-cosec2-identities"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 9.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.3 Trigonometry", num="2.3", page="24",
    rows=[("use trigonometrical identities for the simplification and exact evaluation of expressions, and in the course of solving equations, and select an identity or identities appropriate to the context, showing familiarity in particular with the use of<br />&ndash; sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ and cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ",
           "e.g. solving tan θ + cot θ = 4, 2 sec<sup>2</sup>θ − tan θ = 5, 3 cos θ + 2 sin θ = 1.")],
    extra_note="This lesson covers the first of the four identities listed in this bullet. The compound-angle formulae are Lesson 10, the double-angle formulae Lesson 11, and the forms R sin(θ ± α) and R cos(θ ± α), which solve 3 cos θ + 2 sin θ = 1, are Lesson 12.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the identities tan θ ≡ sin θ/cos θ and sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 (Paper 1, Section 1.5)",
        "sec, cosec and cot, their graphs and their exact values (Lesson 8)",
        "solving equations that are quadratic in some function of x, such as tan<sup>2</sup>x = 1 + tan x (Paper 1, Section 1.1)",
        "finding all solutions of a trigonometric equation in an interval (Paper 1, Section 1.5)"]))

intro = card(h2("Introduction") +
    p("In Paper 1 you used sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 to replace sin<sup>2</sup>θ by 1 − cos<sup>2</sup>θ and so turn an equation into a quadratic in cos θ. This lesson gives two more identities of the same kind, built from the reciprocal functions of Lesson 8.") +
    p("The new identities link tan with sec, and cot with cosec. They let you rewrite an equation that mixes, say, sec<sup>2</sup>θ and tan θ as a quadratic in tan θ alone, which you can then solve by factorising or by the formula.") +
    p("The sign ≡ means &ldquo;is identically equal to&rdquo;: the two sides are equal for <strong>every</strong> value of θ for which they are defined, not just for particular solutions."))

s1 = card(h2("1. Deriving the Identities") +
    p("Divide every term of sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 by <strong>cos<sup>2</sup>θ</strong>: sin<sup>2</sup>θ/cos<sup>2</sup>θ + 1 ≡ 1/cos<sup>2</sup>θ, which is tan<sup>2</sup>θ + 1 ≡ sec<sup>2</sup>θ.") +
    p("Divide every term by <strong>sin<sup>2</sup>θ</strong> instead: 1 + cos<sup>2</sup>θ/sin<sup>2</sup>θ ≡ 1/sin<sup>2</sup>θ, which is 1 + cot<sup>2</sup>θ ≡ cosec<sup>2</sup>θ.") +
    formula("sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ &nbsp;&nbsp;&nbsp; cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ",
            "Both identities are in the MF19 formula list (page 44), together with sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 and tan θ ≡ sin θ/cos θ. Pairs to remember: tan goes with sec, cot goes with cosec.") +
    table(["Identity", "Useful rearrangements"], [
        ["sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1", "sin<sup>2</sup>θ ≡ 1 − cos<sup>2</sup>θ; &nbsp;cos<sup>2</sup>θ ≡ 1 − sin<sup>2</sup>θ"],
        ["sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ", "tan<sup>2</sup>θ ≡ sec<sup>2</sup>θ − 1; &nbsp;sec<sup>2</sup>θ − tan<sup>2</sup>θ ≡ 1"],
        ["cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ", "cot<sup>2</sup>θ ≡ cosec<sup>2</sup>θ − 1; &nbsp;cosec<sup>2</sup>θ − cot<sup>2</sup>θ ≡ 1"]]) +
    worked(1, p("It is given that cot A = −12/5 and that 90° &lt; A &lt; 180°. Without a calculator, find the exact values of cosec A and sec A."),
           p("cosec<sup>2</sup>A = 1 + cot<sup>2</sup>A = 1 + 144/25 = 169/25, so cosec A = ±13/5.") +
           p("A is in the second quadrant, where sin A &gt; 0, so <strong>cosec A = 13/5</strong>.") +
           p("tan A = 1/cot A = −5/12, so sec<sup>2</sup>A = 1 + 25/144 = 169/144 and sec A = ±13/12. cos A &lt; 0 in the second quadrant, so <strong>sec A = −13/12</strong>.") +
           p("Check: sin A = 5/13 and cos A = −12/13 give sin<sup>2</sup>A + cos<sup>2</sup>A = (25 + 144)/169 = 1.", "color:#4A5568;")) +
    note("Take care", "A square root gives two signs. Always use the quadrant to choose the sign of sec, cosec or cot."))

s2 = card(h2("2. Solving Equations") +
    p("The plan: use an identity so that the equation contains <strong>only one</strong> trigonometric function, rearrange to a quadratic, factorise, and solve each factor. Reject any value outside the range of the function, such as cosec θ = ½.") +
    worked(2, p("Solve 2 sec<sup>2</sup>θ − tan θ = 5 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
           p("Replace sec<sup>2</sup>θ by 1 + tan<sup>2</sup>θ: 2(1 + tan<sup>2</sup>θ) − tan θ = 5, so 2 tan<sup>2</sup>θ − tan θ − 3 = 0.") +
           p("Factorise: (2 tan θ − 3)(tan θ + 1) = 0, so tan θ = 1.5 or tan θ = −1.") +
           p("tan θ = 1.5: θ = 56.3° or 56.3° + 180° = 236.3°. tan θ = −1: θ = 135° or 315°.") +
           p("<strong>θ = 56.3°, 135°, 236.3°, 315°</strong>")) +
    worked(3, p("Solve tan θ + cot θ = 4 for 0° &lt; θ &lt; 360°, giving exact answers."),
           p("Write cot θ = 1/tan θ and multiply through by tan θ: tan<sup>2</sup>θ + 1 = 4 tan θ, so tan<sup>2</sup>θ − 4 tan θ + 1 = 0.") +
           p("The formula gives tan θ = (4 ± √12)/2 = 2 ± √3.") +
           p("tan 75° = 2 + √3 and tan 15° = 2 − √3 (you will prove these in Lesson 10), so with period 180°:") +
           p("<strong>θ = 15°, 75°, 195°, 255°</strong>. Figure 9.1 confirms four solutions.")) +
    fig("fig9-1-tan-plus-cot.png", 1, "y = tan θ + cot θ (drawn from its equation) meets the line y = 4 four times between 0° and 360°: at 15°, 75°, 195° and 255°. The graph never lies between y = −2 and y = 2.",
        "Graph of y = tan theta plus cot theta from 0 to 360 degrees, with asymptotes at 90, 180, 270 and 360 degrees, U-shaped branches with minimum 2 and inverted branches with maximum minus 2. The line y = 4 crosses it at 15, 75, 195 and 255 degrees.") +
    worked(4, p("Solve 2 cot<sup>2</sup>θ + 5 cosec θ = 1 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
           p("Replace cot<sup>2</sup>θ by cosec<sup>2</sup>θ − 1: 2 cosec<sup>2</sup>θ − 2 + 5 cosec θ = 1, so 2 cosec<sup>2</sup>θ + 5 cosec θ − 3 = 0.") +
           p("Factorise: (2 cosec θ − 1)(cosec θ + 3) = 0, so cosec θ = ½ or cosec θ = −3.") +
           p("cosec θ = ½ is impossible because |cosec θ| ≥ 1; <strong>reject it</strong>. cosec θ = −3 gives sin θ = −1/3.") +
           p("sin<sup>−1</sup>(−1/3) = −19.47°, so θ = 180° + 19.47° = 199.5° or θ = 360° − 19.47° = 340.5°.") +
           p("<strong>θ = 199.5° or θ = 340.5°</strong>")))

s3 = card(h2("3. Proving Identities") +
    p("To prove an identity, start with one side (usually the more complicated one) and change it step by step into the other side. Do not work on both sides at once, and do not start from the statement you are trying to prove.") +
    worked(5, p("Prove that sec<sup>2</sup>θ + cosec<sup>2</sup>θ ≡ sec<sup>2</sup>θ cosec<sup>2</sup>θ."),
           p("LHS = 1/cos<sup>2</sup>θ + 1/sin<sup>2</sup>θ") +
           p("= (sin<sup>2</sup>θ + cos<sup>2</sup>θ)/(cos<sup>2</sup>θ sin<sup>2</sup>θ)") +
           p("= 1/(cos<sup>2</sup>θ sin<sup>2</sup>θ) &nbsp;&nbsp;(using sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1)") +
           p("= sec<sup>2</sup>θ cosec<sup>2</sup>θ = <strong>RHS</strong>.") +
           p("Check at θ = 30°: LHS = 4/3 + 4 = 16/3 and RHS = (4/3)(4) = 16/3. A numerical check helps catch errors but is not a proof.", "color:#4A5568;")) +
    note("Strategy", "Useful moves: write everything in terms of sin and cos; combine fractions over a common denominator; replace sec<sup>2</sup>θ − tan<sup>2</sup>θ or cosec<sup>2</sup>θ − cot<sup>2</sup>θ by 1; and factorise a difference of two squares."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;cosec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ.&rdquo;",
     "cosec pairs with cot: cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ. It comes from dividing sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 by sin<sup>2</sup>θ. Check at θ = 45°: cosec<sup>2</sup>45° = 2 = 1 + cot<sup>2</sup>45°."),
    ("&ldquo;sec<sup>2</sup>A = 169/144, so sec A = 13/12.&rdquo;",
     "The square root gives ±13/12. Choose the sign from the quadrant of A: in the second quadrant cos A &lt; 0, so sec A = −13/12.")])

apps = applications([
    ("Ramps and inclines", "For a slope at angle θ, length/run = sec θ and rise/run = tan θ. The identity sec<sup>2</sup>θ = 1 + tan<sup>2</sup>θ is Pythagoras' theorem for the slope, written per metre of run."),
    ("Navigation and surveying", "Surveyors often record a gradient (tan θ) rather than an angle. The slope distance per unit of horizontal distance is then √(1 + tan<sup>2</sup>θ) = sec θ, with no need to find θ itself."),
    ("Calculus ahead", "The derivative of tan x is sec<sup>2</sup>x (Lesson 13). Writing tan<sup>2</sup>x = sec<sup>2</sup>x − 1 is the key step in integrating tan<sup>2</sup>x (Lesson 17)."),
    ("Optics and lenses", "Formulae for light passing through glass at an angle contain sec<sup>2</sup>θ terms; replacing them by 1 + tan<sup>2</sup>θ lets designers work directly with the slope of a ray.")])

summ = summary([
    "<strong>sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ</strong> (divide sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1 by cos<sup>2</sup>θ).",
    "<strong>cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ</strong> (divide by sin<sup>2</sup>θ). Both are in MF19.",
    "Use them to turn an equation into a quadratic in one function, for example tan θ or cosec θ.",
    "Reject values outside the range: |sec θ| ≥ 1, |cosec θ| ≥ 1, |sin θ| ≤ 1, |cos θ| ≤ 1.",
    "Choose the sign of a square root from the quadrant.",
    "Prove an identity by changing one side into the other; a numerical check is not a proof."])

prac = practice([
    (p("Simplify fully: (a) (sec<sup>2</sup>θ − 1)cos<sup>2</sup>θ, (b) (cosec<sup>2</sup>θ − 1) tan θ."),
     "(a) sin<sup>2</sup>θ &nbsp; (b) cot θ"),
    (p("It is given that sec A = −3 and that 90° &lt; A &lt; 180°. Find the exact values of tan A, cot A and cosec A."),
     "tan A = −2√2, cot A = −√2/4, cosec A = 3√2/4"),
    (p("Solve 3 tan<sup>2</sup>θ − sec θ − 1 = 0 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place where necessary."),
     "θ = 41.4°, 180°, 318.6°"),
    (p("Solve cot θ + 3 tan θ = 4 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place where necessary."),
     "θ = 18.4°, 45°, 198.4°, 225°"),
    (p("Solve cosec<sup>2</sup>x = 3 cot x + 5 for 0 ≤ x ≤ 2π, giving answers in radians correct to 3 significant figures, or exactly where possible."),
     "x = 0.245, 3π/4, 3.39, 7π/4")])

book = bookrefs([
    dict(section="Chapter 3 Trigonometry: &ldquo;Reciprocal trigonometrical functions&rdquo; (the identities tan<sup>2</sup>θ + 1 ≡ sec<sup>2</sup>θ and 1 + cot<sup>2</sup>θ ≡ cosec<sup>2</sup>θ)", pages="53&ndash;54",
         examples="Example 3.2 (page 53)", keypoints="Chapter 3 Key Points (page 77)",
         exercise="Exercise 3A, questions 3, 4 and 7 (pages 54&ndash;55)")])
res = resources(book, "2.3", "24")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 10: Compound Angle Formulae",
                     "You will expand sin(A ± B), cos(A ± B) and tan(A ± B), and use the expansions for exact values, simplification and solving equations.")]
HTML = lesson(N, "The Identities sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ and cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ", "Topic 2.3: Trigonometry &middot; Lesson 9", parts)

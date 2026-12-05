import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 12
FOLD = "p2-lesson12-r-form"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 12.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.3 Trigonometry", num="2.3", page="24",
    rows=[("use trigonometrical identities for the simplification and exact evaluation of expressions, and in the course of solving equations, and select an identity or identities appropriate to the context, showing familiarity in particular with the use of<br />&ndash; the expression of a sin θ + b cos θ in the forms R sin(θ ± α) and R cos(θ ± α)",
           "e.g. solving tan θ + cot θ = 4, 2 sec<sup>2</sup>θ − tan θ = 5, 3 cos θ + 2 sin θ = 1.")],
    extra_note="This lesson covers the last of the four identities listed in this bullet and solves the syllabus example 3 cos θ + 2 sin θ = 1. It completes Section 2.3.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the compound-angle formulae (Lesson 10)",
        "sin<sup>2</sup>α + cos<sup>2</sup>α ≡ 1 and tan α ≡ sin α/cos α (Paper 1, Section 1.5)",
        "the greatest and least values of sin and cos, and transformations of their graphs (Paper 1, Sections 1.2 and 1.5)",
        "finding all solutions of a trigonometric equation in an interval (Paper 1, Section 1.5)"]))

intro = card(h2("Introduction") +
    p("Add a cosine wave to a sine wave of the same period and you get another wave of that period, just taller and shifted sideways. Figure 12.1 shows 3 cos θ + 2 sin θ: it is a single cosine curve with maximum √13 at θ = 33.7°.") +
    p("Writing a sin θ + b cos θ as a <strong>single</strong> sine or cosine, R sin(θ ± α) or R cos(θ ± α), is called the <strong>R form</strong> (or harmonic form). Once an expression is in this form, its maximum and minimum values can be read off, and an equation such as 3 cos θ + 2 sin θ = 1 becomes a one-step equation in cos.") +
    fig("fig12-1-sum-of-waves.png", 1, "3 cos θ (dotted) and 2 sin θ (dashed) add to 3 cos θ + 2 sin θ (solid), drawn from their equations. The sum is a single wave with maximum √13 at 33.7° and minimum −√13 at 213.7°.",
        "Graphs of y = 3 cos theta, y = 2 sin theta and their sum from 0 to 360 degrees. The sum is a cosine-shaped wave with maximum root 13 at 33.7 degrees and minimum minus root 13 at 213.7 degrees."))

s1 = card(h2("1. The Form R cos(θ − α)") +
    p("Expand the target form and match coefficients. For a cos θ + b sin θ = R cos(θ − α) = R cos θ cos α + R sin θ sin α:") +
    formula("R cos α = a, &nbsp; R sin α = b &nbsp; ⇒ &nbsp; R = √(a<sup>2</sup> + b<sup>2</sup>), &nbsp; tan α = b/a",
            "Not in MF19: you must derive R and α each time from the compound-angle expansion, which is in MF19. R is taken positive, and α is usually acute (0° &lt; α &lt; 90°).") +
    p("Squaring and adding gives R<sup>2</sup>(cos<sup>2</sup>α + sin<sup>2</sup>α) = a<sup>2</sup> + b<sup>2</sup>; dividing gives tan α = b/a. Always use the matching equations, not a memorised rule, because the signs change with the form.") +
    worked(1, p("Express 3 cos θ + 2 sin θ in the form R cos(θ − α), where R &gt; 0 and 0° &lt; α &lt; 90°. Give α correct to 2 decimal places."),
           p("R cos(θ − α) = R cos θ cos α + R sin θ sin α, so R cos α = 3 and R sin α = 2.") +
           p("R = √(9 + 4) = √13. tan α = 2/3, so α = 33.69°.") +
           p("<strong>3 cos θ + 2 sin θ = √13 cos(θ − 33.69°)</strong>.") +
           p("Check at θ = 0°: √13 cos(−33.69°) = 3.606 × 0.832 = 3.00.", "color:#4A5568;")))

s2 = card(h2("2. The Other Forms") +
    p("The method is the same for each form. Only the matching equations change.") +
    table(["Form", "Expands to", "Match"], [
        ["R sin(θ + α)", "R sin θ cos α + R cos θ sin α", "for a sin θ + b cos θ"],
        ["R sin(θ − α)", "R sin θ cos α − R cos θ sin α", "for a sin θ − b cos θ"],
        ["R cos(θ + α)", "R cos θ cos α − R sin θ sin α", "for a cos θ − b sin θ"],
        ["R cos(θ − α)", "R cos θ cos α + R sin θ sin α", "for a cos θ + b sin θ"]]) +
    p("Choose the form whose signs match the expression, so that α comes out acute.") +
    worked(2, p("(a) Express √3 sin θ + cos θ in the form R sin(θ + α), giving exact values. (b) Express 5 sin x − 2 cos x in the form R sin(x − α), where 0° &lt; α &lt; 90°."),
           p("(a) R sin θ cos α + R cos θ sin α: R cos α = √3 and R sin α = 1. R = √(3 + 1) = 2 and tan α = 1/√3, so α = 30°.") +
           p("<strong>√3 sin θ + cos θ = 2 sin(θ + 30°)</strong>.") +
           p("(b) R sin x cos α − R cos x sin α: R cos α = 5 and R sin α = 2. R = √29 and tan α = 2/5, so α = 21.80°.") +
           p("<strong>5 sin x − 2 cos x = √29 sin(x − 21.80°)</strong>.") +
           p("Check (b) at x = 90°: 5 sin 90° − 2 cos 90° = 5, and √29 sin 68.20° = 5.385 × 0.9285 = 5.00.", "color:#4A5568;")))

s3 = card(h2("3. Maximum and Minimum Values") +
    p("Since −1 ≤ cos(θ − α) ≤ 1, the expression R cos(θ − α) lies between −R and R. The maximum R occurs when θ − α = 0° (or 360°); the minimum −R when θ − α = 180°.") +
    worked(3, p("(a) Find the maximum and minimum values of 8 cos θ + 15 sin θ, and the values of θ between 0° and 360° at which they occur. (b) Hence find the greatest value of 1/(20 − 8 cos θ − 15 sin θ)."),
           p("(a) R = √(64 + 225) = 17 and tan α = 15/8, so α = 61.93°: 8 cos θ + 15 sin θ = 17 cos(θ − 61.93°).") +
           p("Maximum <strong>17</strong> when θ − 61.93° = 0°, so θ = <strong>61.9°</strong>. Minimum <strong>−17</strong> when θ − 61.93° = 180°, so θ = <strong>241.9°</strong>.") +
           p("(b) The fraction is greatest when the denominator 20 − 17 cos(θ − 61.93°) is least, which is 20 − 17 = 3. Greatest value <strong>1/3</strong>.") +
           note("Take care", "In (b) the largest value of the fraction comes from the <em>smallest</em> denominator. Always check that the denominator cannot be zero: here it is never less than 3.")))

s4 = card(h2("4. Solving Equations") +
    p("To solve a cos θ + b sin θ = c, write the left side in R form, then solve cos(θ − α) = c/R. Widen the interval for θ − α before you find the angles.") +
    worked(4, p("Solve 3 cos θ + 2 sin θ = 1 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
           p("From Worked Example 1: √13 cos(θ − 33.69°) = 1, so cos(θ − 33.69°) = 1/√13.") +
           p("θ − 33.69° lies between −33.69° and 326.31°. cos<sup>−1</sup>(1/√13) = 73.90°, so θ − 33.69° = 73.90° or 360° − 73.90° = 286.10°.") +
           p("<strong>θ = 107.6° or θ = 319.8°</strong>.") +
           p("Check θ = 107.6°: 3 cos 107.6° + 2 sin 107.6° = −0.907 + 1.907 = 1.00.", "color:#4A5568;")) +
    fig("fig12-2-solve.png", 2, "The curve y = √13 cos(θ − 33.7°) meets the line y = 1 at θ = 107.6° and θ = 319.8°, agreeing with Worked Example 4.",
        "Graph of y = root 13 cos(theta minus 33.7 degrees) from 0 to 360 degrees crossing the horizontal line y = 1 at 107.6 and 319.8 degrees.") +
    worked(5, p("Solve sin x + √3 cos x = 1 for 0 ≤ x ≤ 2π, giving exact answers."),
           p("R sin(x + α): R cos α = 1, R sin α = √3, so R = 2 and α = π/3. The equation is 2 sin(x + π/3) = 1, so sin(x + π/3) = ½.") +
           p("x + π/3 lies between π/3 and 7π/3, so x + π/3 = 5π/6 or 13π/6 (π/6 is too small).") +
           p("<strong>x = π/2 or x = 11π/6</strong>.") +
           p("Check x = π/2: sin(π/2) + √3 cos(π/2) = 1 + 0 = 1.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;For 3 cos θ + 2 sin θ = R cos(θ − α), tan α = 3/2.&rdquo;",
     "Match the coefficients: R cos α = 3 and R sin α = 2, so tan α = (R sin α)/(R cos α) = 2/3. Write the two equations out every time."),
    ("&ldquo;cos(θ − 33.69°) = 1/√13 gives θ − 33.69° = 73.90° only, so θ = 107.6°.&rdquo;",
     "cos is also positive in the fourth quadrant, so θ − 33.69° = 286.10° as well. Work out the interval for θ − α first, then list every angle in it.")])

apps = applications([
    ("Sound", "Two notes of the same pitch played slightly out of step combine into one note. Its loudness depends on the amplitude R = √(a<sup>2</sup> + b<sup>2</sup>), which is why sound can grow louder or almost vanish when two speakers play together."),
    ("Electricity", "In an AC circuit with a resistor and a coil, the voltage is a sin ωt + b cos ωt. Engineers write it as R sin(ωt + α) to read off the peak voltage R and the phase angle α."),
    ("Tides", "Tide-height models add several sine and cosine terms. Combining terms of the same period into R cos(t − α) gives the height of the tide and the time of high water directly."),
    ("Mechanics", "A force F pulling a box at angle θ above the horizontal has an effect a cos θ + b sin θ. The R form shows the angle α that makes this largest, so the least force is needed.")])

summ = summary([
    "a sin θ + b cos θ can always be written as R sin(θ ± α) or R cos(θ ± α), a single wave of the same period.",
    "Expand the target form and match: for example R cos α = a, R sin α = b, so <strong>R = √(a<sup>2</sup> + b<sup>2</sup>)</strong> and <strong>tan α = b/a</strong>.",
    "Choose the form whose signs match the expression so that α is acute; this method is not in MF19.",
    "The maximum is R and the minimum is −R; find θ from θ − α = 0° or 180° (for the cos form).",
    "To solve a cos θ + b sin θ = c, solve cos(θ − α) = c/R over the widened interval for θ − α."])

kt = key_terms("2.3: Trigonometry", [
    ["Secant, cosecant, cotangent", "sec θ = 1/cos θ, cosec θ = 1/sin θ, cot θ = 1/tan θ = cos θ/sin θ."],
    ["Identity", "An equation that is true for every value of the variable, written with ≡, such as sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ."],
    ["Pythagorean identities", "sin<sup>2</sup>θ + cos<sup>2</sup>θ ≡ 1, sec<sup>2</sup>θ ≡ 1 + tan<sup>2</sup>θ, cosec<sup>2</sup>θ ≡ 1 + cot<sup>2</sup>θ."],
    ["Compound-angle formulae", "Expansions of sin(A ± B), cos(A ± B) and tan(A ± B)."],
    ["Double-angle formulae", "sin 2A ≡ 2 sin A cos A, cos 2A ≡ cos<sup>2</sup>A − sin<sup>2</sup>A, tan 2A ≡ 2 tan A/(1 − tan<sup>2</sup>A)."],
    ["R form", "a sin θ + b cos θ written as R sin(θ ± α) or R cos(θ ± α), with R = √(a<sup>2</sup> + b<sup>2</sup>)."],
    ["Amplitude", "The greatest distance of a wave from its central value; for R cos(θ − α) it is R."],
    ["Asymptote", "A line a graph approaches but never meets, such as x = 90° for y = sec x."]])

prac = practice([
    (p("Express 2 cos θ + 3 sin θ in the form R cos(θ − α), where R &gt; 0 and 0° &lt; α &lt; 90°, giving α correct to 2 decimal places."),
     "√13 cos(θ − 56.31°)"),
    (p("Express 6 sin x − 8 cos x in the form R sin(x − α), where R &gt; 0 and 0° &lt; α &lt; 90°."),
     "10 sin(x − 53.13°)"),
    (p("Find the maximum and minimum values of 7 + 5 sin θ − 12 cos θ, and the values of θ between 0° and 360° at which they occur."),
     "5 sin θ − 12 cos θ = 13 sin(θ − 67.38°): maximum 20 at θ = 157.4°, minimum −6 at θ = 337.4°"),
    (p("Solve 4 sin θ + 3 cos θ = 2 for 0° ≤ θ ≤ 360°, giving answers correct to 1 decimal place."),
     "5 sin(θ + 36.87°) = 2: θ = 119.6° or 346.7°"),
    (p("Solve √2 cos x − √2 sin x = 1 for 0 ≤ x ≤ 2π, giving exact answers."),
     "2 cos(x + π/4) = 1: x = π/12 or 17π/12")])

book = bookrefs([
    dict(section="Chapter 3 Trigonometry: &ldquo;The forms r cos(&theta; &plusmn; &alpha;), r sin(&theta; &plusmn; &alpha;)&rdquo; and &ldquo;Using these forms&rdquo;", pages="66&ndash;70",
         examples="Example 3.6 (page 68)", keypoints="Chapter 3 Key Point 5 (page 77)",
         exercise="Exercise 3D (pages 70&ndash;73); Exercise 3E, question 4 (page 75)")])
res = resources(book, "2.3", "24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, kt, prac, res, end_badge(N),
         coming_next("Topic 2.3 Quiz: Trigonometry",
                     "Test yourself on sec, cosec and cot, the Pythagorean identities, the compound-angle and double-angle formulae and the R forms before you start differentiation.")]
HTML = lesson(N, "The R Forms: a sin θ + b cos θ", "Topic 2.3: Trigonometry &middot; Lesson 12", parts)

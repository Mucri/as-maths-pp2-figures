import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 2
FOLD = "p2-lesson02-modulus-equations-inequalities"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 2.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.1 Algebra", num="2.1", page="23",
    rows=[("understand the meaning of |x|, sketch the graph of y = |ax + b| and use relations such as |a| = |b| ⇔ a<sup>2</sup> = b<sup>2</sup> and |x – a| &lt; b ⇔ a – b &lt; x &lt; a + b when solving equations and inequalities",
           "Graphs of y = |f(x)| and y = f(|x|) for non-linear functions f are not included.<br /><br />e.g. |3x – 2| = |2x + 7|, 2x + 5 &lt; |x + 1|")],
    extra_note="Lesson 1 covered the meaning of |x| and the graph of y = |ax + b|. This lesson covers the rest of the bullet: using the relations to solve equations and inequalities. Polynomial division and the factor and remainder theorems are Lessons 3 and 4.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["Lesson 1: the meaning of |x| and sketching y = |ax + b|",
        "solving quadratic equations and quadratic inequalities, such as (x − 1)(x − 5) &lt; 0 (Paper 1, Section 1.1)",
        "expanding brackets such as (3x − 2)<sup>2</sup> (IGCSE)",
        "writing solution sets with inequality signs, using a number line (IGCSE; syllabus prior knowledge, page 18)"]))

intro = card(h2("Introduction") +
    p("A quality inspector accepts a rod if its length is within 0.5 mm of 120 mm. That rule is a modulus inequality: |L − 120| ≤ 0.5. Many conditions about &ldquo;how far from&rdquo; or &ldquo;how close to&rdquo; are naturally written with a modulus, and solving them is the skill of this lesson.") +
    p("You will meet two algebraic tools. The first, <strong>|a| = |b| ⇔ a<sup>2</sup> = b<sup>2</sup></strong>, removes modulus signs by squaring. The second, <strong>|x − a| &lt; b ⇔ a − b &lt; x &lt; a + b</strong>, turns a distance statement into an interval.") +
    p("Squaring is fast but is only safe when both sides are moduli (or both sides are known to be non-negative). When one side is an ordinary expression, you will use cases or a sketch instead, and check every answer. Knowing which method to use, and when to reject a root, is what earns the marks."))

s1 = card(h2("1. Distance Statements as Intervals") +
    p("Because |x − a| is the distance between x and a, the inequality |x − a| &lt; b says that x is <strong>less than b away from a</strong>. That describes an interval centred on a.") +
    formula("|x − a| &lt; b ⇔ a − b &lt; x &lt; a + b",
            "and |x − a| &gt; b ⇔ x &lt; a − b or x &gt; a + b (b &gt; 0). Not in the MF19 formula list: learn both.") +
    fig("fig2-1-intervals.png", 1, "|x − 3| &lt; 2 is the interval of points within 2 of 3. |x − 3| &gt; 2 is everything further than 2 from 3, so it is two separate pieces.",
        "Two number lines. On the first, the interval from 1 to 5 is shaded with open circles at 1 and 5 and centre 3 marked. On the second, everything to the left of 1 and to the right of 5 is shaded.") +
    worked(1, p("(a) Solve |x − 3| &lt; 5.") + p("(b) Express the inequality 1 &lt; x &lt; 9 in the form |x − a| &lt; b."),
           p("(a) a = 3 and b = 5, so 3 − 5 &lt; x &lt; 3 + 5, giving <strong>−2 &lt; x &lt; 8</strong>.") +
           p("(b) The centre is the midpoint, a = (1 + 9)/2 = 5. The half-width is b = (9 − 1)/2 = 4. So <strong>|x − 5| &lt; 4</strong>.") +
           p("Check: |x − 5| &lt; 4 gives 5 − 4 &lt; x &lt; 5 + 4, which is 1 &lt; x &lt; 9.", "color:#4A5568;")))

s2 = card(h2("2. Equations of the Form |f(x)| = |g(x)|") +
    p("Since |a|<sup>2</sup> = a<sup>2</sup>, two moduli are equal exactly when their squares are equal. Squaring removes both modulus signs at once and never creates a false root here, because both sides are already non-negative.") +
    formula("|a| = |b| ⇔ a<sup>2</sup> = b<sup>2</sup> ⇔ a = b or a = −b",
            "The last form gives the <strong>case method</strong>: solve f(x) = g(x) and f(x) = −g(x).") +
    worked(2, p("Solve the equation |3x − 2| = |2x + 7|."),
           p("<strong>Squaring method.</strong> (3x − 2)<sup>2</sup> = (2x + 7)<sup>2</sup>") +
           p("9x<sup>2</sup> − 12x + 4 = 4x<sup>2</sup> + 28x + 49, so 5x<sup>2</sup> − 40x − 45 = 0, which is x<sup>2</sup> − 8x − 9 = 0.") +
           p("(x − 9)(x + 1) = 0, so <strong>x = 9 or x = −1</strong>.") +
           p("<strong>Case method.</strong> 3x − 2 = 2x + 7 gives x = 9; 3x − 2 = −(2x + 7) gives 5x = −5, so x = −1.") +
           p("Check: x = 9 gives |25| = |25|; x = −1 gives |−5| = |5|.", "color:#4A5568;")) +
    fig("fig2-2-two-vs.png", 2, "The two V shapes y = |3x − 2| and y = |2x + 7| meet at exactly two points, x = −1 and x = 9, matching the two roots.",
        "Graphs of y = |3x - 2| and y = |2x + 7| on the same axes, meeting at (-1, 5) and (9, 25).") +
    h3("When one side is not a modulus") +
    p("For |f(x)| = g(x), squaring can create a root that does not satisfy the original equation, because it also solves −|f(x)| = g(x). Any root that makes g(x) negative must be <strong>rejected</strong>.") +
    worked(3, p("Solve |x − 4| = 2x + 1."),
           p("Squaring: x<sup>2</sup> − 8x + 16 = 4x<sup>2</sup> + 4x + 1, so 3x<sup>2</sup> + 12x − 15 = 0, which is x<sup>2</sup> + 4x − 5 = 0.") +
           p("(x + 5)(x − 1) = 0, so x = −5 or x = 1.") +
           p("Check the right-hand side. x = −5 gives 2x + 1 = −9 &lt; 0, but a modulus cannot equal a negative number, so x = −5 is <strong>rejected</strong>. x = 1 gives |−3| = 3 and 2(1) + 1 = 3.") +
           p("So the only solution is <strong>x = 1</strong>.")) +
    note("Take care", "After solving |f(x)| = g(x) by squaring or by cases, substitute every root back into the original equation. A root that gives a negative right-hand side must be rejected, and you should say why."))

s3 = card(h2("3. Inequalities by Squaring") +
    p("If both sides of an inequality are moduli, both are non-negative, so squaring keeps the inequality the right way round: |a| &lt; |b| ⇔ a<sup>2</sup> &lt; b<sup>2</sup>. The result is a quadratic inequality, solved by finding the critical values and using the shape of the parabola.") +
    worked(4, p("Solve the inequality |x + 2| &gt; |2x − 3|."),
           p("Square both sides: x<sup>2</sup> + 4x + 4 &gt; 4x<sup>2</sup> − 12x + 9.") +
           p("Rearrange: 0 &gt; 3x<sup>2</sup> − 16x + 5, that is (3x − 1)(x − 5) &lt; 0.") +
           p("The critical values are x = 1/3 and x = 5. The parabola y = (3x − 1)(x − 5) opens upwards, so it is negative between them: <strong>1/3 &lt; x &lt; 5</strong>.") +
           p("Check with x = 2 (inside): |4| = 4 &gt; |1| = 1, true. With x = 6 (outside): |8| = 8 &gt; |9| = 9, false.", "color:#4A5568;")) +
    fig("fig2-3-squaring-inequality.png", 3, "y = |x + 2| (blue) lies above y = |2x − 3| (orange) only between their intersections, x = 1/3 and x = 5 (shaded).",
        "Graphs of y = |x + 2| and y = |2x - 3|. The region between x = 1/3 and x = 5, where the blue graph is above the orange graph, is shaded green."))

s4 = card(h2("4. Inequalities with a Linear Side: Use a Sketch") +
    p("For an inequality such as 2x + 5 &lt; |x + 1|, one side can be negative, so squaring is not safe. Instead, sketch both graphs, find where they meet using the correct arm, and read off where the inequality holds.") +
    table(["Type", "Method", "Watch for"], [
        ["|f(x)| = |g(x)| or |f(x)| &lt; |g(x)|", "square both sides", "quadratic inequality: which side of the critical values?"],
        ["|f(x)| = g(x)", "square or use cases, then check", "reject roots with g(x) &lt; 0"],
        ["|f(x)| &lt; g(x) or g(x) &lt; |f(x)|", "sketch, then cases on each arm", "reject a critical value that is not on its arm"],
        ["|x − a| &lt; b", "write a − b &lt; x &lt; a + b", "&gt; gives two separate pieces"]]) +
    worked(5, p("Solve the inequality 2x + 5 &lt; |x + 1|."),
           p("<strong>Sketch.</strong> y = |x + 1| is a V with vertex (−1, 0). The line y = 2x + 5 is steeper than either arm (Figure 2.4).") +
           p("<strong>Right arm</strong> (x ≥ −1): 2x + 5 = x + 1 gives x = −4, which is not ≥ −1, so it is rejected.") +
           p("<strong>Left arm</strong> (x &lt; −1): 2x + 5 = −(x + 1) gives 3x = −6, so x = −2, which is &lt; −1.") +
           p("The only meeting point is (−2, 1). The line is below the V to the left of this point, so <strong>x &lt; −2</strong>.") +
           p("Check with x = −3: 2(−3) + 5 = −1 &lt; |−2| = 2, true. With x = 0: 5 &lt; 1, false.", "color:#4A5568;")) +
    fig("fig2-4-line-and-v.png", 4, "The line y = 2x + 5 meets y = |x + 1| only at (−2, 1). To the left of that point the line is below the V, which is the solution set x &lt; −2.",
        "The V-shaped graph y = |x + 1| and the line y = 2x + 5, meeting at (-2, 1). The region x < -2, where the line is below the V, is shaded.") +
    note("Take care", "Squaring 2x + 5 &lt; |x + 1| would give (2x + 5)<sup>2</sup> &lt; (x + 1)<sup>2</sup>, which is wrong for x &lt; −2.5, where the left-hand side is negative. Square only when both sides are non-negative."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Squaring both sides is always allowed, so |x − 4| = 2x + 1 gives x = −5 or x = 1.&rdquo;",
     "Squaring also solves −|x − 4| = 2x + 1, so it can add roots. x = −5 makes 2x + 1 = −9, and a modulus cannot be negative, so it is rejected. Only x = 1 is a solution."),
    ("&ldquo;|x − 3| &gt; 2 means −2 &gt; x − 3 &gt; 2.&rdquo;",
     "That inequality has no solutions. &ldquo;More than 2 away from 3&rdquo; is two separate pieces: <strong>x &lt; 1 or x &gt; 5</strong>.")])

apps = applications([
    ("Manufacturing tolerance", "A rod is accepted if |L − 120| ≤ 0.5, with L in mm. This is the interval 119.5 ≤ L ≤ 120.5, the form a − b ≤ x ≤ a + b from Section 1."),
    ("Thermostat band", "A heating system switches on when the room temperature T °C satisfies |T − 21| &gt; 1.5, so when T &lt; 19.5 or T &gt; 22.5. Inside the band the system rests."),
    ("Equidistant points", "A rest stop on a straight road is to be the same distance from towns at positions 2 km and 14 km: |x − 2| = |x − 14| gives x = 8 km, the midpoint."),
    ("Error bounds", "A measured value m with an error of at most 0.05 lies in |m − m<sub>true</sub>| ≤ 0.05. A reading of 3.42 means the true value is between 3.37 and 3.47.")])

summ = summary([
    "<strong>|x − a| &lt; b ⇔ a − b &lt; x &lt; a + b</strong>, and |x − a| &gt; b ⇔ x &lt; a − b or x &gt; a + b.",
    "<strong>|a| = |b| ⇔ a<sup>2</sup> = b<sup>2</sup></strong>, so |f(x)| = |g(x)| can be solved by squaring or by f(x) = ±g(x).",
    "|f(x)| &lt; |g(x)| ⇔ [f(x)]<sup>2</sup> &lt; [g(x)]<sup>2</sup>, which gives a quadratic inequality.",
    "For |f(x)| = g(x), check every root and reject any that make g(x) negative.",
    "For inequalities with a linear side, sketch the V and the line, solve on each arm, reject values not on their arm, then read the answer from the sketch."])

prac = practice([
    (p("(a) Solve |2x + 3| = 7. &nbsp;(b) Solve |x − 1| ≥ 4."),
     "(a) x = 2 or x = −5 &nbsp; (b) x ≤ −3 or x ≥ 5"),
    (p("Express the inequality −3 &lt; x &lt; 7 in the form |x − a| &lt; b."),
     "|x − 2| &lt; 5"),
    (p("Solve the equation |x + 5| = |3x − 1|."),
     "x = 3 or x = −1"),
    (p("Solve the inequality |2x − 1| &lt; |x + 4|."),
     "−1 &lt; x &lt; 5"),
    (p("Solve the inequality 3x − 2 &gt; |x + 2|."),
     "x &gt; 2")])

book = bookrefs([dict(section="Chapter 1 Algebra: &ldquo;Inequalities involving the modulus sign&rdquo;", pages="19&ndash;21",
    examples="Examples 1.14&ndash;1.16 (pages 19&ndash;20); Example 1.17 (page 21)", keypoints="Chapter 1 Key Points 5&ndash;6 (page 22)",
    exercise="Exercise 1C, questions 1&ndash;3 and 5&ndash;8 (pages 21&ndash;22)")])
res = resources(book, "2.1", "23")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 3: Polynomial Division",
                     "You will divide polynomials of degree up to 4 by linear and quadratic polynomials, and identify the quotient and the remainder.")]
HTML = lesson(N, "Modulus Equations and Inequalities", "Topic 2.1: Algebra &middot; Lesson 2", parts)

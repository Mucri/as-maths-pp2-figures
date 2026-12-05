import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 18
FOLD = "p2-lesson18-trapezium-rule"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 18.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.5 Integration", num="2.5", page="25",
    rows=[("understand and use the trapezium rule to estimate the value of a definite integral",
           "Including use of sketch graphs in simple cases to determine whether the trapezium rule gives an over-estimate or an under-estimate.")],
    extra_note="This lesson covers the third bullet of Section 2.5. It completes Section 2.5.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["definite integrals as areas under curves (Paper 1, Section 1.8)",
        "the area of a trapezium, ½(a + b)h (prior knowledge)",
        "the second derivative and the shape of a curve (Paper 1, Section 1.7)",
        "integrating e<sup>ax + b</sup>, 1/(ax + b) and the trigonometric functions (Lessons 16 and 17)"]))

intro = card(h2("Introduction") +
    p("Many definite integrals cannot be found exactly with the methods you know: ∫<sub>0</sub><sup>1</sup> e<sup>x<sup>2</sup></sup> dx and ∫<sub>0</sub><sup>2</sup> √(1 + x<sup>3</sup>) dx are two examples. But the integral is still an area, and an area can be estimated.") +
    p("The <strong>trapezium rule</strong> splits the area into vertical strips of equal width and replaces the curve on each strip by a straight line, so each strip becomes a trapezium. Adding the areas of the trapezia gives an estimate of the integral. A sketch of the curve tells you whether the estimate is too big or too small."))

s1 = card(h2("1. The Trapezium Rule") +
    p("Split the interval from a to b into n strips of width h = (b − a)/n. The ordinates (heights) are y<sub>0</sub> = f(a), y<sub>1</sub> = f(a + h), … , y<sub>n</sub> = f(b). Each trapezium has area ½h(y<sub>i</sub> + y<sub>i + 1</sub>). Adding them, every inner ordinate is counted twice:") +
    formula("∫<sub>a</sub><sup>b</sup> y dx ≈ ½h{y<sub>0</sub> + 2(y<sub>1</sub> + y<sub>2</sub> + … + y<sub>n − 1</sub>) + y<sub>n</sub>}, &nbsp; h = (b − a)/n",
            "The trapezium rule is <strong>not</strong> in the MF19 formula list (pages 43&ndash;45). Learn it.") +
    note("Strips and ordinates", "n strips need n + 1 ordinates. &ldquo;Use 4 intervals&rdquo; means 5 values of y. Keep at least 4 decimal places in the y-values and round only the final answer."))

s2 = card(h2("2. Setting Out the Working") +
    p("A table of x and y keeps the working clear. Work in radians for any trigonometric function.") +
    worked(1, p("Use the trapezium rule with 4 intervals to estimate ∫<sub>0</sub><sup>2</sup> √(1 + x<sup>3</sup>) dx, giving your answer correct to 3 significant figures."),
           p("h = (2 − 0)/4 = 0.5.") +
           table(["x", "y = √(1 + x<sup>3</sup>)"],
                 [["0", "1"], ["0.5", "1.0607"], ["1", "1.4142"], ["1.5", "2.0917"], ["2", "3"]]) +
           p("Estimate = ½ × 0.5 × {1 + 2(1.0607 + 1.4142 + 2.0917) + 3} = 0.25 × 13.1332 = 3.2833.") +
           p("<strong>≈ 3.28</strong>.")) +
    fig("fig18-1-trapezia.png", 1, "The four trapezia used in Worked Example 1 under y = √(1 + x<sup>3</sup>), with the curve drawn from its equation. Their tops are chords joining the ordinates y<sub>0</sub> to y<sub>4</sub>.",
        "Graph of y = root of 1 plus x cubed from 0 to 2 with four shaded trapezia of width 0.5 underneath it, their top corners on the curve at the ordinates y0 to y4."))

s3 = card(h2("3. Over-Estimate or Under-Estimate?") +
    p("The top of each trapezium is a chord of the curve. Whether the chord lies above or below the curve depends on which way the curve bends.") +
    fig("fig18-2-over-under.png", 2, "Left: where the curve bends upwards (convex, d<sup>2</sup>y/dx<sup>2</sup> &gt; 0), each chord lies above it, so the trapezium rule over-estimates. Right: where the curve bends downwards (concave, d<sup>2</sup>y/dx<sup>2</sup> &lt; 0), each chord lies below it, so the rule under-estimates.",
        "Two sketches. On the left, a curve bending upwards with two trapezia whose top edges lie above the curve. On the right, a curve bending downwards with two trapezia whose top edges lie below the curve.") +
    table(["Shape of the curve on [a, b]", "Trapezium rule gives"], [
        ["bends upwards (convex), d<sup>2</sup>y/dx<sup>2</sup> &gt; 0", "an <strong>over-estimate</strong>"],
        ["bends downwards (concave), d<sup>2</sup>y/dx<sup>2</sup> &lt; 0", "an <strong>under-estimate</strong>"],
        ["changes its bend in the interval", "no simple conclusion"]]) +
    p("In an exam you can justify your answer with a sketch: draw the curve and one trapezium, and say whether its top lies above or below the curve.") +
    worked(2, p("Use the trapezium rule with 4 intervals to estimate ∫<sub>0</sub><sup>1</sup> e<sup>x<sup>2</sup></sup> dx, and state, with a reason, whether it is an over-estimate or an under-estimate."),
           p("h = 0.25. y-values at x = 0, 0.25, 0.5, 0.75, 1: 1, 1.0645, 1.2840, 1.7551, 2.7183.") +
           p("Estimate = ½ × 0.25 × {1 + 2(1.0645 + 1.2840 + 1.7551) + 2.7183} = 0.125 × 11.9255 = <strong>1.49</strong> (3 s.f.).") +
           p("The graph of y = e<sup>x<sup>2</sup></sup> bends upwards on [0, 1], so the tops of the trapezia lie above the curve: an <strong>over-estimate</strong>.") +
           p("For comparison, a computer gives 1.4627, so the estimate is indeed too big.", "color:#4A5568;")))

s4 = card(h2("4. Improving the Estimate") +
    p("More strips make the chords hug the curve more closely, so the estimate improves. Halving h roughly quarters the error.") +
    worked(3, p("Estimate ∫<sub>0</sub><sup>1</sup> 4/(1 + x<sup>2</sup>) dx using the trapezium rule with (a) 2 intervals, (b) 4 intervals. The exact value is π."),
           p("(a) h = 0.5; y = 4, 3.2, 2. Estimate = 0.25 × {4 + 2(3.2) + 2} = <strong>3.1</strong>.") +
           p("(b) h = 0.25; y = 4, 3.7647, 3.2, 2.56, 2. Estimate = 0.125 × {4 + 2(3.7647 + 3.2 + 2.56) + 2} = <strong>3.131</strong> (4 s.f.).") +
           p("The errors are 0.042 and 0.010: four times smaller with twice as many strips.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;With 4 intervals I need 4 y-values.&rdquo;",
     "n intervals need n + 1 ordinates, because the strips share their edges. 4 intervals from 0 to 2 need y at x = 0, 0.5, 1, 1.5 and 2."),
    ("&ldquo;The trapezium rule always gives an over-estimate.&rdquo;",
     "It depends on the shape. Where the curve bends downwards the chords lie below it and the rule under-estimates; use a sketch to decide.")])

apps = applications([
    ("Surveying", "The area of an irregular field or lake is found by measuring its width at equal intervals and applying the trapezium rule to the measurements."),
    ("Medicine", "The total exposure to a drug is the area under a graph of blood concentration against time. Samples are taken at set times and the trapezium rule gives the area."),
    ("Engineering", "The volume of a ship's hull below the waterline is estimated from cross-section areas measured at equal spacings along its length."),
    ("Data science", "When a quantity is only known from readings, such as the speed of a car every second, the trapezium rule estimates the total, such as the distance travelled.")])

summ = summary([
    "<strong>∫<sub>a</sub><sup>b</sup> y dx ≈ ½h{y<sub>0</sub> + 2(y<sub>1</sub> + … + y<sub>n − 1</sub>) + y<sub>n</sub>}</strong> with h = (b − a)/n.",
    "n intervals need n + 1 ordinates; set them out in a table and use radians for trigonometric functions.",
    "The rule is not in MF19: learn it.",
    "Curve bends upwards: <strong>over-estimate</strong>. Curve bends downwards: <strong>under-estimate</strong>. Justify with a sketch.",
    "More intervals give a better estimate."])

kt = key_terms("2.5: Integration", [
    ["Integration", "The reverse of differentiation; a definite integral gives the area under a curve."],
    ["Constant of integration", "The arbitrary constant c added to every indefinite integral."],
    ["Natural logarithm integral", "∫ (1/x) dx = ln |x| + c, the case n = −1 that the power rule cannot handle."],
    ["Linear substitution rule", "If ∫ f(x) dx = F(x) + c, then ∫ f(ax + b) dx = (1/a)F(ax + b) + c."],
    ["Trapezium rule", "∫<sub>a</sub><sup>b</sup> y dx ≈ ½h{y<sub>0</sub> + 2(y<sub>1</sub> + … + y<sub>n − 1</sub>) + y<sub>n</sub>}."],
    ["Ordinate", "The y-value (height) of the curve at one of the equally spaced x-values."],
    ["Over-estimate", "An estimate larger than the true value; the trapezium rule gives one where the curve bends upwards."],
    ["Under-estimate", "An estimate smaller than the true value; the trapezium rule gives one where the curve bends downwards."]])

prac = practice([
    (p("Use the trapezium rule with 4 intervals to estimate ∫<sub>0</sub><sup>2</sup> √(4 + x<sup>2</sup>) dx, giving your answer correct to 3 significant figures."),
     "y = 2, 2.0616, 2.2361, 2.5, 2.8284; estimate 4.61"),
    (p("Use the trapezium rule with 4 intervals to estimate ∫<sub>1</sub><sup>3</sup> ln(1 + x) dx, giving your answer correct to 3 significant figures. State whether this is an over-estimate or an under-estimate, giving a reason."),
     "2.15; an under-estimate, because y = ln(1 + x) bends downwards"),
    (p("Use the trapezium rule with 2 intervals to estimate ∫<sub>0</sub><sup>π/3</sup> sec x dx, giving your answer correct to 3 significant figures."),
     "h = π/6; y = 1, 1.1547, 2; estimate 1.39"),
    (p("(a) Use the trapezium rule with 2 intervals to estimate ∫<sub>0</sub><sup>1</sup> e<sup>2x</sup> dx. (b) Find the exact value. (c) Find the percentage error in (a)."),
     "(a) 3.46 &nbsp; (b) ½(e<sup>2</sup> − 1) = 3.19 &nbsp; (c) 8.2%"),
    (p("Sketch y = 1/(1 + x) for 0 ≤ x ≤ 4. Use the trapezium rule with 4 intervals to estimate ∫<sub>0</sub><sup>4</sup> 1/(1 + x) dx and say whether it is an over-estimate or an under-estimate. Compare with the exact value."),
     "1.68, an over-estimate (the curve bends upwards); exact value ln 5 = 1.61")])

book = bookrefs([
    dict(section="Chapter 5 Integration: &ldquo;Numerical integration&rdquo; (the trapezium rule and its accuracy)", pages="128&ndash;131",
         examples="the worked estimate in the text (pages 129&ndash;130)", keypoints="Chapter 5 Key Point 5 (page 135)",
         exercise="Exercise 5C (pages 131&ndash;135)")])
res = resources(book, "2.5", "25")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, kt, prac, res, end_badge(N),
         coming_next("Topic 2.5 Quiz: Integration",
                     "Test yourself on integrating e<sup>ax + b</sup>, 1/(ax + b) and the trigonometric functions, using identities, and the trapezium rule before you start numerical methods.")]
HTML = lesson(N, "The Trapezium Rule", "Topic 2.5: Integration &middot; Lesson 18", parts)

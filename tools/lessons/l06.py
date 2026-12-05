import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 6
FOLD = "p2-lesson06-ex-lnx-exponential-equations"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 6.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.2 Logarithmic and exponential functions", num="2.2", page="23",
    rows=[("understand the definition and properties of e<sup>x</sup> and ln x, including their relationship as inverse functions and their graphs",
           "Including knowledge of the graph of y = e<sup>kx</sup> for both positive and negative values of k."),
          ("use logarithms to solve equations and inequalities in which the unknown appears in indices",
           "e.g. 2<sup>x</sup> &lt; 5, 3 × 2<sup>3x − 1</sup> &lt; 5, 3<sup>x + 1</sup> = 4<sup>2x − 1</sup>.")],
    extra_note="This lesson covers the second and third bullets of Section 2.2. Logarithms and the laws of logarithms were Lesson 5; transforming relationships to linear form is Lesson 7.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["logarithms and the three laws of logarithms, and converting between index form and logarithm form (Lesson 5)",
        "inverse functions and the reflection of a graph in the line y = x (Paper 1, Section 1.2)",
        "transformations of graphs such as y = f(x) + a and y = af(x) (Paper 1, Section 1.2)",
        "solving equations that are quadratic in some function of x (Paper 1, Section 1.1)",
        "solving linear inequalities, including reversing the sign when you multiply or divide by a negative number (IGCSE; syllabus prior knowledge, page 18)"]))

intro = card(h2("Introduction") +
    p("Suppose 1 dollar earns 100% interest in a year. Paid once, it becomes 2 dollars. Paid in two halves, it becomes (1.5)<sup>2</sup> = 2.25 dollars; paid monthly, (1 + 1/12)<sup>12</sup> ≈ 2.61 dollars. However often the interest is added, the total never passes <strong>e = 2.718 28…</strong>. This number is the natural base for growth and decay, and the function e<sup>x</sup> is called <strong>the exponential function</strong>.") +
    p("The logarithm to base e has its own name and notation: the <strong>natural logarithm</strong>, written <strong>ln x</strong>. Because ln x undoes e<sup>x</sup>, the two graphs are reflections of each other in the line y = x.") +
    p("In the second half of the lesson you will use logarithms to bring an unknown down from an index, first in equations and then in inequalities. Inequalities need one extra check: the logarithm of a number between 0 and 1 is <strong>negative</strong>, and dividing by a negative number reverses the inequality sign."))

s1 = card(h2("1. The Exponential Function and y = e<sup>kx</sup>") +
    p("The number e = 2.718 28… is irrational, like π. Your calculator has an e<sup>x</sup> key (often SHIFT + ln). The usual laws of indices hold: e<sup>a</sup> × e<sup>b</sup> = e<sup>a + b</sup>, (e<sup>a</sup>)<sup>n</sup> = e<sup>na</sup> and e<sup>−a</sup> = 1/e<sup>a</sup>.") +
    formula("y = e<sup>kx</sup>: &nbsp;passes through (0, 1), &nbsp;y &gt; 0 for all x, &nbsp;asymptote y = 0",
            "k &gt; 0: increasing (growth). &nbsp;k &lt; 0: decreasing (decay). The larger |k| is, the steeper the curve.") +
    fig("fig6-1-ekx-graphs.png", 1, "Graphs of y = e<sup>kx</sup> for k = 1, 2, −1 and −0.5, drawn from their equations. Every curve passes through (0, 1) and approaches the x-axis without reaching it. y = e<sup>−x</sup> is the reflection of y = e<sup>x</sup> in the y-axis.",
        "Graphs of y = e to the x, e to the 2x, e to the minus x and e to the minus 0.5x. All pass through (0, 1); the first two increase, the last two decrease towards the x-axis.") +
    table(["Graph", "Key features"], [
        ["y = e<sup>x</sup>", "y-intercept 1; asymptote y = 0; increasing"],
        ["y = e<sup>−2x</sup>", "y-intercept 1; asymptote y = 0; decreasing"],
        ["y = 3 + 2e<sup>x</sup>", "y-intercept 5; asymptote y = 3; y = e<sup>x</sup> stretched by factor 2 parallel to the y-axis, then translated up 3"],
        ["y = 4 − e<sup>−x</sup>", "y-intercept 3; asymptote y = 4; y = e<sup>−x</sup> reflected in the x-axis, then translated up 4"]]) +
    note("Sketching", "On every sketch of an exponential graph, show the y-intercept (put x = 0) and draw the asymptote with its equation. The curve gets closer and closer to the asymptote but never touches it."))

s2 = card(h2("2. The Natural Logarithm ln x") +
    p("ln x means log<sub>e</sub> x, so all the laws of logarithms from Lesson 5 apply to it. Since e<sup>x</sup> and ln x undo each other, they are <strong>inverse functions</strong>.") +
    formula("y = e<sup>x</sup> ⇔ x = ln y &nbsp;&nbsp;(y &gt; 0)",
            "ln(e<sup>x</sup>) = x for all x; &nbsp;e<sup>ln x</sup> = x for x &gt; 0; &nbsp;ln 1 = 0; &nbsp;ln e = 1. These are not in the MF19 formula list: learn them. MF19 (pages 44&ndash;45) lists only the derivatives and integrals of e<sup>x</sup> and ln x, which you will use in Lessons 13 and 16.") +
    fig("fig6-2-ex-and-lnx.png", 2, "y = ln x is the reflection of y = e<sup>x</sup> in the line y = x. The point (0, 1) on y = e<sup>x</sup> matches (1, 0) on y = ln x, and (1, e) matches (e, 1). The horizontal asymptote y = 0 becomes the vertical asymptote x = 0.",
        "Graphs of y = e to the x and y = ln x, reflections of each other in the dashed line y = x. Marked points: (0, 1), (1, e) on the exponential curve and (1, 0), (e, 1) on the logarithm curve.") +
    table(["", "y = e<sup>x</sup>", "y = ln x"], [
        ["Domain", "all real x", "x &gt; 0"],
        ["Range", "y &gt; 0", "all real y"],
        ["Crosses an axis at", "(0, 1)", "(1, 0)"],
        ["Asymptote", "y = 0", "x = 0"]]) +
    p("To remove an e, take ln of both sides. To remove an ln, use each side as a power of e.") +
    worked(1, p("Solve these equations, giving each answer exactly and correct to 3 significant figures: (a) e<sup>3x + 2</sup> = 8, (b) ln(2x − 5) = 1.5."),
           p("(a) Take ln of both sides: 3x + 2 = ln 8, so <strong>x = (ln 8 − 2)/3 = 0.0265</strong> (3 s.f.).") +
           p("(b) Use each side as a power of e: 2x − 5 = e<sup>1.5</sup>, so <strong>x = (e<sup>1.5</sup> + 5)/2 = 4.74</strong> (3 s.f.).") +
           p("Check (b): 2(4.7408) − 5 = 4.4817 &gt; 0, so ln(2x − 5) exists, and ln 4.4817 = 1.5.", "color:#4A5568;")) +
    worked(2, p("Solve the equation e<sup>x</sup> − 6e<sup>−x</sup> = 1, giving your answer exactly."),
           p("Multiply every term by e<sup>x</sup> (which is never zero): e<sup>2x</sup> − 6 = e<sup>x</sup>.") +
           p("Let u = e<sup>x</sup>: u<sup>2</sup> − u − 6 = 0, so (u − 3)(u + 2) = 0, giving u = 3 or u = −2.") +
           p("e<sup>x</sup> = −2 is impossible because e<sup>x</sup> &gt; 0 for every x, so that root is <strong>rejected</strong>. e<sup>x</sup> = 3 gives <strong>x = ln 3</strong>.") +
           p("Check: e<sup>ln 3</sup> − 6e<sup>−ln 3</sup> = 3 − 6(1/3) = 1.", "color:#4A5568;")))

s3 = card(h2("3. Equations with the Unknown in an Index") +
    p("When the two sides cannot be written as powers of the same base, take logarithms of both sides (ln or log<sub>10</sub>; either works) and use the power law to bring the indices down.") +
    formula("a<sup>f(x)</sup> = b<sup>g(x)</sup> &nbsp;⇒&nbsp; f(x) ln a = g(x) ln b",
            "ln a and ln b are just numbers. Expand the brackets, collect the x terms on one side and factorise out x.") +
    worked(3, p("Solve the equation 5<sup>2x − 1</sup> = 3<sup>x + 2</sup>, giving your answer correct to 3 significant figures."),
           p("Take ln of both sides: (2x − 1) ln 5 = (x + 2) ln 3.") +
           p("Expand: 2x ln 5 − ln 5 = x ln 3 + 2 ln 3.") +
           p("Collect x terms: x(2 ln 5 − ln 3) = ln 5 + 2 ln 3, so x = ln 45 / ln(25/3) = 3.8067… / 2.1203…") +
           p("<strong>x = 1.80</strong> (3 s.f.)") +
           p("Check: 5<sup>2(1.7954) − 1</sup> = 5<sup>2.5907</sup> ≈ 64.7 and 3<sup>3.7954</sup> ≈ 64.7.", "color:#4A5568;")) +
    note("Take care", "Keep full calculator values of ln 3 and ln 5 until the last line. Rounding them to 2 decimal places part-way through can change the third significant figure of the answer."))

s4 = card(h2("4. Inequalities with the Unknown in an Index") +
    p("Take logarithms in the same way. Before you divide by a logarithm, decide whether it is positive or negative.") +
    table(["Base a", "ln a", "Dividing by ln a"], [
        ["a &gt; 1 (for example 2, 3, e); y = a<sup>x</sup> increases", "positive", "the inequality sign is <strong>kept</strong>"],
        ["0 &lt; a &lt; 1 (for example 0.85, 0.5); y = a<sup>x</sup> decreases", "negative", "the inequality sign is <strong>reversed</strong>"]]) +
    p("For the syllabus example 2<sup>x</sup> &lt; 5: x ln 2 &lt; ln 5, and ln 2 &gt; 0, so x &lt; ln 5 / ln 2, that is x &lt; 2.32.") +
    worked(4, p("Find the set of values of x for which (a) 4 × 3<sup>2x + 1</sup> &gt; 50, (b) 5 × 0.85<sup>x</sup> &lt; 2. Give boundary values correct to 3 significant figures."),
           p("(a) Divide by 4 first: 3<sup>2x + 1</sup> &gt; 12.5. Take ln: (2x + 1) ln 3 &gt; ln 12.5.") +
           p("ln 3 &gt; 0, so the sign is kept: 2x + 1 &gt; ln 12.5 / ln 3 = 2.2990…, so 2x &gt; 1.2990… and <strong>x &gt; 0.650</strong>.") +
           p("(b) Divide by 5: 0.85<sup>x</sup> &lt; 0.4. Take ln: x ln 0.85 &lt; ln 0.4.") +
           p("ln 0.85 = −0.1625… is <strong>negative</strong>, so dividing by it reverses the sign: x &gt; ln 0.4 / ln 0.85 = 5.638…, so <strong>x &gt; 5.64</strong>.") +
           p("Check (b): 5 × 0.85<sup>6</sup> = 1.89 &lt; 2, while 5 × 0.85<sup>5</sup> = 2.22 &gt; 2.", "color:#4A5568;")) +
    fig("fig6-3-inequality.png", 3, "y = 5 × 0.85<sup>x</sup> is decreasing, so it is below the line y = 2 to the <strong>right</strong> of the crossing point (5.64, 2). This is why the answer to Worked Example 4(b) is x &gt; 5.64 and not x &lt; 5.64.",
        "Graph of y = 5 times 0.85 to the x, decreasing from 5, and the horizontal line y = 2. They cross at (5.64, 2); the region x greater than 5.64, where the curve is below the line, is shaded.") +
    note("Take care", "Give the answer to an inequality question as an inequality, such as x &gt; 5.64, not as a single value. When the sign is reversed, write the reason: &ldquo;since ln 0.85 &lt; 0&rdquo;."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;ln(e<sup>2x</sup> + 4) = 2x + ln 4.&rdquo;",
     "ln only splits products, quotients and powers, never sums. To solve e<sup>2x</sup> + 4 = 9, isolate the exponential first: e<sup>2x</sup> = 5, so x = ½ ln 5."),
    ("&ldquo;From x ln 0.85 &lt; ln 0.4, it follows that x &lt; ln 0.4 / ln 0.85.&rdquo;",
     "ln 0.85 is negative, so dividing by it reverses the inequality: x &gt; ln 0.4 / ln 0.85. The logarithm of any number between 0 and 1 is negative.")])

apps = applications([
    ("Cooling", "A drink at 85 °C in a room at 20 °C cools as T = 20 + 65e<sup>−0.04t</sup> (t in minutes). It reaches 50 °C when e<sup>−0.04t</sup> = 30/65, that is after t = 25 ln(65/30) ≈ 19.3 minutes."),
    ("Continuous interest", "An amount P invested at 5% a year, compounded continuously, grows to Pe<sup>0.05t</sup>. It has doubled once e<sup>0.05t</sup> &gt; 2, that is t &gt; 20 ln 2 ≈ 13.9 years."),
    ("Medicine", "If a body removes 15% of a drug each hour, the amount left after t hours is A<sub>0</sub> × 0.85<sup>t</sup>. Finding when it falls below 40% of the dose is exactly the inequality in Worked Example 4(b)."),
    ("Radiocarbon dating", "Carbon-14 decays as e<sup>−kt</sup> with k = ln 2 / 5730 per year. A sample holding 25% of its original carbon-14 is t = ln 4 / k = 11 460 years old: two half-lives.")])

summ = summary([
    "e = 2.718 28…; <strong>y = e<sup>kx</sup></strong> passes through (0, 1), is always positive and has asymptote y = 0. k &gt; 0 gives growth, k &lt; 0 gives decay.",
    "<strong>ln x = log<sub>e</sub> x</strong>, defined only for x &gt; 0; its graph passes through (1, 0) and has asymptote x = 0.",
    "e<sup>x</sup> and ln x are inverse functions: <strong>ln(e<sup>x</sup>) = x</strong> and <strong>e<sup>ln x</sup> = x</strong>; their graphs are reflections in y = x.",
    "Equations such as e<sup>x</sup> − 6e<sup>−x</sup> = 1 become quadratics in e<sup>x</sup>; reject any value of e<sup>x</sup> that is zero or negative.",
    "For a<sup>f(x)</sup> = b<sup>g(x)</sup>, take logs: <strong>f(x) ln a = g(x) ln b</strong>, then collect the x terms.",
    "In an inequality, dividing by the logarithm of a number between 0 and 1 <strong>reverses</strong> the sign."])

prac = practice([
    (p("Solve, giving exact answers: (a) e<sup>x − 3</sup> = 4, (b) ln(4x + 1) = 2."),
     "(a) x = 3 + ln 4 &nbsp; (b) x = (e<sup>2</sup> − 1)/4"),
    (p("The curve y = 2 + 3e<sup>−2x</sup> crosses the y-axis at A. (a) State the coordinates of A and the equation of the asymptote. (b) Find the x-coordinate of the point on the curve where y = 3, correct to 3 significant figures."),
     "(a) A(0, 5); asymptote y = 2 &nbsp; (b) x = ½ ln 3 = 0.549"),
    (p("Solve the equation 2<sup>x + 3</sup> = 5<sup>x − 1</sup>, giving your answer correct to 3 significant figures."),
     "x = 4.03"),
    (p("Find the set of values of x satisfying each inequality, giving boundary values correct to 3 significant figures: (a) 6<sup>x</sup> &gt; 200, (b) 0.9<sup>2x</sup> ≤ 0.25."),
     "(a) x &gt; 2.96 &nbsp; (b) x ≥ 6.58"),
    (p("By letting u = 3<sup>x</sup>, solve the equation 3<sup>2x</sup> − 4(3<sup>x</sup>) − 21 = 0, giving your answer correct to 3 significant figures."),
     "x = 1.77 (the root 3<sup>x</sup> = −3 is rejected)")])

book = bookrefs([
    dict(section="Chapter 2 Logarithms and exponentials: &ldquo;Exponential functions&rdquo;", pages="28",
         exercise="Exercise 2A, questions 6 and 8 (pages 29&ndash;30): inequalities and equations with the unknown in the index"),
    dict(section="Chapter 2: &ldquo;The natural logarithm function&rdquo; and &ldquo;The exponential function&rdquo;", pages="39&ndash;46",
         examples="Examples 2.7&ndash;2.8 (pages 44&ndash;45); Examples 2.9&ndash;2.10 (page 46)", keypoints="Chapter 2 Key Points (page 50)",
         exercise="Exercise 2C, questions 1&ndash;6 and 12 (pages 47&ndash;49)")])
res = resources(book, "2.2", "23")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 7: Reducing Relationships to Linear Form",
                     "You will take logarithms of y = kx<sup>n</sup> and y = k(a<sup>x</sup>) to turn their graphs into straight lines, and find the constants from the gradient and intercept.")]
HTML = lesson(N, "e<sup>x</sup> and ln x; Exponential Equations and Inequalities", "Topic 2.2: Logarithmic and Exponential Functions &middot; Lesson 6", parts)

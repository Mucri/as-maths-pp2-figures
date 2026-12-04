import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 5
FOLD = "p2-lesson05-logarithms-laws"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 5.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.2 Logarithmic and exponential functions", num="2.2", page="23",
    rows=[("understand the relationship between logarithms and indices, and use the laws of logarithms (excluding change of base)", "")],
    extra_note="This lesson covers the first bullet of Section 2.2. e<sup>x</sup> and ln x, and equations and inequalities with the unknown in the index, are Lesson 6; transforming relationships to linear form is Lesson 7.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the laws of indices, including a<sup>0</sup> = 1, a<sup>−n</sup> = 1/a<sup>n</sup> and a<sup>1/n</sup> = ⁿ√a (IGCSE; syllabus prior knowledge, page 18)",
        "inverse functions and the reflection of a graph in the line y = x (Paper 1, Section 1.2)",
        "solving quadratic equations by factorising or by the formula (Paper 1, Section 1.1)"]))

intro = card(h2("Introduction") +
    p("How many times must you double 1 to reach 1024? The answer, 10, is a <strong>logarithm</strong>: the power to which 2 must be raised to give 1024. A logarithm answers the question &ldquo;what power?&rdquo;, so every fact about indices has a matching fact about logarithms.") +
    p("In this lesson you will convert between index form and logarithm form, learn the three laws of logarithms and the two special values, and use them to simplify expressions and solve equations.") +
    p("Logarithms only exist for positive numbers. That single fact causes most lost marks in this topic: every solution of a logarithmic equation must be checked to see that it does not ask for the logarithm of zero or of a negative number."))

s1 = card(h2("1. Logarithms and Indices") +
    formula("y = a<sup>x</sup> ⇔ x = log<sub>a</sub> y &nbsp;&nbsp;(a &gt; 0, a ≠ 1, y &gt; 0)",
            "Read log<sub>a</sub> y as &ldquo;the power of a that gives y&rdquo;. Not in the MF19 formula list: learn it.") +
    table(["Index form", "Logarithm form", "In words"], [
        ["2<sup>5</sup> = 32", "log<sub>2</sub> 32 = 5", "2 to the power 5 is 32"],
        ["10<sup>−2</sup> = 0.01", "log<sub>10</sub> 0.01 = −2", "negative powers give numbers between 0 and 1"],
        ["9<sup>1/2</sup> = 3", "log<sub>9</sub> 3 = 1/2", "fractional powers are roots"],
        ["a<sup>0</sup> = 1", "log<sub>a</sub> 1 = 0", "the log of 1 is always 0"],
        ["a<sup>1</sup> = a", "log<sub>a</sub> a = 1", "the log of the base is always 1"]]) +
    p("Because y = a<sup>x</sup> and x = log<sub>a</sub> y undo each other, the graph of y = log<sub>a</sub> x is the reflection of y = a<sup>x</sup> in the line y = x.") +
    fig("fig5-1-index-and-log.png", 1, "y = log<sub>2</sub>x is the reflection of y = 2<sup>x</sup> in y = x. Each point (p, q) on one graph matches (q, p) on the other, for example (2, 4) and (4, 2), and (0, 1) and (1, 0).",
        "Graphs of y = 2 to the x and y = log base 2 of x, reflected in the dashed line y = x. Matching points (0, 1) and (1, 0), (1, 2) and (2, 1), (2, 4) and (4, 2) are marked.") +
    worked(1, p("Without a calculator, find the values of (a) log<sub>2</sub> 32, (b) log<sub>3</sub> (1/9), (c) log<sub>5</sub> √5, (d) log<sub>10</sub> 0.001."),
           p("(a) 32 = 2<sup>5</sup>, so log<sub>2</sub> 32 = <strong>5</strong>.") +
           p("(b) 1/9 = 3<sup>−2</sup>, so log<sub>3</sub> (1/9) = <strong>−2</strong>.") +
           p("(c) √5 = 5<sup>1/2</sup>, so log<sub>5</sub> √5 = <strong>1/2</strong>.") +
           p("(d) 0.001 = 10<sup>−3</sup>, so log<sub>10</sub> 0.001 = <strong>−3</strong>.") +
           p("Check (b): 3<sup>−2</sup> = 1/3<sup>2</sup> = 1/9.", "color:#4A5568;")))

s2 = card(h2("2. The Laws of Logarithms") +
    p("Each law comes from a law of indices. For the first: let log<sub>a</sub> x = p and log<sub>a</sub> y = q, so x = a<sup>p</sup> and y = a<sup>q</sup>. Then xy = a<sup>p + q</sup>, so log<sub>a</sub>(xy) = p + q.") +
    formula("log<sub>a</sub>(xy) = log<sub>a</sub> x + log<sub>a</sub> y")+
    formula("log<sub>a</sub>(x/y) = log<sub>a</sub> x − log<sub>a</sub> y")+
    formula("log<sub>a</sub>(x<sup>k</sup>) = k log<sub>a</sub> x",
            "These hold for x &gt; 0, y &gt; 0. They are not in the MF19 formula list: learn them. The change-of-base rule is not required in Paper 2.") +
    table(["Law of indices", "Matching law of logarithms"], [
        ["a<sup>p</sup> × a<sup>q</sup> = a<sup>p+q</sup>", "log(xy) = log x + log y"],
        ["a<sup>p</sup> ÷ a<sup>q</sup> = a<sup>p−q</sup>", "log(x/y) = log x − log y"],
        ["(a<sup>p</sup>)<sup>k</sup> = a<sup>pk</sup>", "log(x<sup>k</sup>) = k log x"],
        ["a<sup>0</sup> = 1", "log 1 = 0"]]) +
    worked(2, p("(a) Write 2 log 3 + log 4 − log 6 as a single logarithm, in its simplest form.") +
              p("(b) Given that log<sub>a</sub> 2 = p and log<sub>a</sub> 3 = q, express log<sub>a</sub> 18 and log<sub>a</sub> (8/9) in terms of p and q."),
           p("(a) Power law first: 2 log 3 = log 9. Then log 9 + log 4 − log 6 = log(9 × 4 ÷ 6) = <strong>log 6</strong>.") +
           p("(b) 18 = 2 × 3<sup>2</sup>, so log<sub>a</sub> 18 = log<sub>a</sub> 2 + 2 log<sub>a</sub> 3 = <strong>p + 2q</strong>.") +
           p("8/9 = 2<sup>3</sup>/3<sup>2</sup>, so log<sub>a</sub>(8/9) = 3 log<sub>a</sub> 2 − 2 log<sub>a</sub> 3 = <strong>3p − 2q</strong>.") +
           p("Check (a) with base 10: 2(0.4771) + 0.6021 − 0.7782 = 0.7782 = log 6.", "color:#4A5568;")) +
    note("Take care", "There is no law for log(x + y). log 2 + log 3 is log 6, but log(2 + 3) is log 5, which is different. Also, log x / log y is <strong>not</strong> log x − log y."))

s3 = card(h2("3. Solving Logarithmic Equations") +
    p("A standard method: use the laws to collect everything into <strong>one logarithm on each side</strong> (or one logarithm equal to a number), convert to index form, solve, and then <strong>check the domain</strong>.") +
    fig("fig5-2-log-graphs.png", 2, "Every logarithm graph passes through (1, 0) and exists only for x &gt; 0 (the shaded region has no logarithms). A solution that makes any logarithm in the equation act on zero or a negative number must be rejected.",
        "Graphs of y = log base 2 of x and y = log base 10 of x, both passing through (1, 0). The point (8, 3) is marked on the base 2 graph. The region x less than 0 is shaded.") +
    worked(3, p("Solve the equation log<sub>2</sub>(x + 2) + log<sub>2</sub>(x − 1) = 2."),
           p("Product law: log<sub>2</sub>[(x + 2)(x − 1)] = 2.") +
           p("Index form: (x + 2)(x − 1) = 2<sup>2</sup> = 4, so x<sup>2</sup> + x − 6 = 0, which is (x + 3)(x − 2) = 0.") +
           p("x = 2 or x = −3. For x = −3, log<sub>2</sub>(x − 1) = log<sub>2</sub>(−4) is undefined, so x = −3 is <strong>rejected</strong>.") +
           p("<strong>x = 2</strong>. Check: log<sub>2</sub> 4 + log<sub>2</sub> 1 = 2 + 0 = 2.")) +
    worked(4, p("Solve the equation 2 log<sub>3</sub> x − log<sub>3</sub>(x − 2) = 2."),
           p("Power and quotient laws: log<sub>3</sub>[x<sup>2</sup>/(x − 2)] = 2.") +
           p("Index form: x<sup>2</sup>/(x − 2) = 3<sup>2</sup> = 9, so x<sup>2</sup> = 9x − 18, which is x<sup>2</sup> − 9x + 18 = 0, or (x − 3)(x − 6) = 0.") +
           p("Both roots satisfy x &gt; 2, so both logarithms exist: <strong>x = 3 or x = 6</strong>.") +
           p("Check x = 6: 2 log<sub>3</sub> 6 − log<sub>3</sub> 4 = log<sub>3</sub>(36/4) = log<sub>3</sub> 9 = 2.", "color:#4A5568;")) +
    note("Take care", "Check each root in the <strong>original</strong> equation, not in the combined one. log<sub>2</sub>[(x + 2)(x − 1)] exists at x = −3, but log<sub>2</sub>(x − 1) does not."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;log(x + 3) = log x + log 3.&rdquo;",
     "The product law is log(xy) = log x + log y. log x + log 3 = log(3x), not log(x + 3). There is no law that splits the log of a sum."),
    ("&ldquo;Both roots of the quadratic are solutions of the logarithmic equation.&rdquo;",
     "A logarithm of zero or of a negative number is undefined. Substitute each root into every logarithm of the <strong>original</strong> equation and reject any root that fails.")])

apps = applications([
    ("Acidity: pH", "pH = −log<sub>10</sub>[H<sup>+</sup>]. A solution with [H<sup>+</sup>] = 10<sup>−3</sup> mol/l has pH 3; one with 10 times the concentration has pH 2, because log(10x) = 1 + log x."),
    ("Sound level", "Sound level in decibels is 10 log<sub>10</sub>(I/I<sub>0</sub>). Doubling the intensity adds 10 log<sub>10</sub> 2 ≈ 3 dB, an application of the product law."),
    ("Earthquake magnitude", "Magnitude scales are logarithmic: an increase of 1 in magnitude means 10 times the amplitude of ground motion, since log<sub>10</sub>(10A) = 1 + log<sub>10</sub>A."),
    ("Computer science", "Binary search halves a sorted list at each step, so a list of n items needs about log<sub>2</sub> n steps: about 20 steps for a million items, because 2<sup>20</sup> ≈ 10<sup>6</sup>.")])

summ = summary([
    "<strong>y = a<sup>x</sup> ⇔ x = log<sub>a</sub> y</strong>, for a &gt; 0, a ≠ 1 and y &gt; 0.",
    "<strong>log<sub>a</sub> 1 = 0</strong> and <strong>log<sub>a</sub> a = 1</strong>.",
    "<strong>log(xy) = log x + log y</strong>, <strong>log(x/y) = log x − log y</strong> and <strong>log(x<sup>k</sup>) = k log x</strong>.",
    "There is no law for log(x + y).",
    "y = log<sub>a</sub> x is the reflection of y = a<sup>x</sup> in y = x; it passes through (1, 0) and needs x &gt; 0.",
    "To solve a log equation: combine into one logarithm, convert to index form, solve, then reject any root that makes a logarithm undefined."])

prac = practice([
    (p("Without a calculator, find (a) log<sub>2</sub> 128, (b) log<sub>7</sub> (1/49), (c) log<sub>9</sub> 3, (d) log<sub>8</sub> 4."),
     "(a) 7 &nbsp; (b) −2 &nbsp; (c) 1/2 &nbsp; (d) 2/3"),
    (p("Write as a single logarithm in its simplest form: (a) 3 log 2 + log 5 − log 4, (b) 2 log x + log y − ½ log z."),
     "(a) log 10 &nbsp; (b) log(x<sup>2</sup>y/√z)"),
    (p("Given that log<sub>a</sub> x = p and log<sub>a</sub> y = q, express in terms of p and q: (a) log<sub>a</sub>(x<sup>2</sup>y), (b) log<sub>a</sub>(x/y), (c) log<sub>a</sub>√(xy), (d) log<sub>a</sub>(ax<sup>3</sup>)."),
     "(a) 2p + q &nbsp; (b) p − q &nbsp; (c) (p + q)/2 &nbsp; (d) 1 + 3p"),
    (p("Solve the equation log<sub>3</sub>(x + 1) + log<sub>3</sub>(x − 1) = 1."),
     "x = 2"),
    (p("Solve the equation 2 log<sub>5</sub> x − log<sub>5</sub>(x + 4) = 1, giving your answer to 3 significant figures."),
     "x = 7.62")])

book = bookrefs([
    dict(section="Chapter 2 Logarithms and exponentials: &ldquo;Logarithms&rdquo; and &ldquo;Logarithms to the base 10&rdquo;", pages="23&ndash;24",
         examples="Example 2.1 (page 24)", keypoints="Chapter 2 Key Points (page 50)", exercise="Exercise 2A, questions 1&ndash;3 (pages 29&ndash;30)"),
    dict(section="Chapter 2: &ldquo;The laws of logarithms&rdquo; and &ldquo;Graphs of logarithms&rdquo;", pages="25&ndash;27",
         examples="Examples 2.2&ndash;2.3 (pages 25&ndash;26)", keypoints="Chapter 2 Key Points (page 50)", exercise="Exercise 2A, questions 4&ndash;5 (pages 29&ndash;30)")])
res = resources(book, "2.2", "23")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 6: e<sup>x</sup> and ln x; Exponential Equations and Inequalities",
                     "You will meet the natural logarithm and the exponential function, and use logarithms to solve equations and inequalities with the unknown in the index.")]
HTML = lesson(N, "Logarithms and the Laws of Logarithms", "Topic 2.2: Logarithmic and Exponential Functions &middot; Lesson 5", parts)

import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 7
FOLD = "p2-lesson07-linear-form"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 7.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.2 Logarithmic and exponential functions", num="2.2", page="23",
    rows=[("use logarithms to transform a given relationship to linear form, and hence determine unknown constants by considering the gradient and/or intercept.",
           "e.g.<br />y = kx<sup>n</sup> gives ln y = ln k + n ln x which is linear in ln x and ln y<br />y = k(a<sup>x</sup>) gives ln y = ln k + x ln a which is linear in x and ln y.")],
    extra_note="This lesson covers the fourth bullet of Section 2.2 and completes the topic. The other bullets were Lessons 5 and 6.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["the gradient of a line through two points, and the form Y = mX + c (Paper 1, Section 1.3)",
        "the laws of logarithms, especially ln(ab) = ln a + ln b and ln(a<sup>n</sup>) = n ln a (Lesson 5)",
        "converting between ln and e: if ln k = c then k = e<sup>c</sup> (Lesson 6)",
        "the shapes of graphs of y = kx<sup>n</sup> (syllabus prior knowledge, page 18)"]))

intro = card(h2("Introduction") +
    p("A set of experimental points that lies on a curve is hard to analyse: is it a power law, an exponential, or something else, and what are its constants? A straight line is much easier. Two numbers, its gradient and its intercept, describe it completely.") +
    p("In this lesson you take logarithms of a given relationship so that its graph becomes a straight line. The constants in the relationship can then be read from the gradient and the intercept of that line.") +
    p("There are two relationships to know. For a <strong>power law</strong> y = kx<sup>n</sup>, plot ln y against <strong>ln x</strong>. For an <strong>exponential law</strong> y = k(a<sup>x</sup>), plot ln y against <strong>x</strong>. Most mistakes come from mixing these up, or from forgetting that the intercept is ln k and not k."))

s1 = card(h2("1. Power Laws: y = kx<sup>n</sup>") +
    p("Take natural logarithms of both sides and use the product and power laws:") +
    formula("y = kx<sup>n</sup> &nbsp;⇒&nbsp; ln y = n ln x + ln k",
            "Compare with Y = mX + c: plot <strong>Y = ln y</strong> against <strong>X = ln x</strong>. Gradient = n; intercept = ln k, so k = e<sup>intercept</sup>. The same method works with log<sub>10</sub>; then k = 10<sup>intercept</sup>. None of this is in the MF19 formula list.") +
    fig("fig7-1-power-law-straightened.png", 1, "The points of y = 2x<sup>1.5</sup> at x = 1, 2, 3 and 4 lie on a curve (top). The same points plotted as (ln x, ln y) lie on a straight line with gradient 1.5 and intercept ln 2 ≈ 0.693 (bottom).",
        "Top panel: curve y = 2x to the power 1.5 with four marked points. Bottom panel: the same four points plotted as ln y against ln x, lying on a straight line with gradient 1.5 and intercept ln 2.") +
    worked(1, p("The variables x and y satisfy y = kx<sup>n</sup>, where k and n are constants. The graph of ln y against ln x is a straight line passing through the points (0.4, 1.9) and (2.0, 0.7), as shown in Figure 7.2. Find the values of n and k, and find y when x = 3, giving k and y correct to 3 significant figures."),
           p("Linear form: ln y = n ln x + ln k, a line with gradient n and intercept ln k.") +
           p("Gradient: n = (0.7 − 1.9)/(2.0 − 0.4) = −1.2/1.6 = <strong>−0.75</strong>.") +
           p("Intercept: substitute (0.4, 1.9): 1.9 = −0.75 × 0.4 + ln k, so ln k = 2.2 and <strong>k = e<sup>2.2</sup> = 9.03</strong> (3 s.f.).") +
           p("When x = 3: y = 9.025… × 3<sup>−0.75</sup> = <strong>3.96</strong> (3 s.f.).") +
           p("Check with the other point: −0.75 × 2.0 + 2.2 = 0.7.", "color:#4A5568;")) +
    fig("fig7-2-power-law-line.png", 2, "The line ln y = −0.75 ln x + 2.2 through (0.4, 1.9) and (2.0, 0.7). The gradient −1.2/1.6 gives n; the intercept on the ln y axis is ln k, not k.",
        "Straight line of ln y against ln x through (0.4, 1.9) and (2.0, 0.7), with a run of 1.6 and a fall of 1.2 marked, and the intercept 2.2 on the ln y axis marked.") +
    note("Take care", "The intercept is <strong>ln k</strong>. In Worked Example 1 the intercept is 2.2, so k = e<sup>2.2</sup> = 9.03, not 2.2."))

s2 = card(h2("2. Exponential Laws: y = k(a<sup>x</sup>)") +
    p("Here x is an index, so the power law brings x itself down:") +
    formula("y = k(a<sup>x</sup>) &nbsp;⇒&nbsp; ln y = (ln a) x + ln k",
            "Plot <strong>ln y</strong> against <strong>x</strong> (not ln x). Gradient = ln a, so a = e<sup>gradient</sup>; intercept = ln k, so k = e<sup>intercept</sup>.") +
    table(["Law", "Plot", "Gradient", "Intercept"], [
        ["y = kx<sup>n</sup>", "ln y against ln x", "n", "ln k"],
        ["y = k(a<sup>x</sup>)", "ln y against x", "ln a", "ln k"],
        ["y = Ae<sup>bx</sup>", "ln y against x", "b", "ln A"]]) +
    p("If log<sub>10</sub> is used instead of ln, the gradients are the same and the intercept is log<sub>10</sub> k, so k = 10<sup>intercept</sup> (and a = 10<sup>gradient</sup> for an exponential law).") +
    worked(2, p("The variables x and y satisfy y = k(a<sup>x</sup>). The graph of ln y against x is a straight line passing through (1.5, 2.8) and (4, 4.3), as shown in Figure 7.3. Find the values of a and k, correct to 3 significant figures."),
           p("Linear form: ln y = x ln a + ln k.") +
           p("Gradient: ln a = (4.3 − 2.8)/(4 − 1.5) = 1.5/2.5 = 0.6, so <strong>a = e<sup>0.6</sup> = 1.82</strong> (3 s.f.).") +
           p("Intercept: 2.8 = 0.6 × 1.5 + ln k, so ln k = 1.9 and <strong>k = e<sup>1.9</sup> = 6.69</strong> (3 s.f.).") +
           p("Check: 0.6 × 4 + 1.9 = 4.3. The gradient is positive, so a &gt; 1 and y increases with x.", "color:#4A5568;")) +
    fig("fig7-3-exponential-law-line.png", 3, "For y = k(a<sup>x</sup>), ln y is plotted against x itself. The gradient 0.6 is ln a, so a = e<sup>0.6</sup>; the intercept 1.9 is ln k.",
        "Straight line of ln y against x through (1.5, 2.8) and (4, 4.3), with run 2.5 and rise 1.5 marked and intercept 1.9 marked on the ln y axis.") +
    note("Take care", "If the question says &ldquo;show that the graph of ln y against x is a straight line&rdquo;, write the equation ln y = x ln a + ln k and say that it has the form Y = mX + c with Y = ln y and X = x."))

s3 = card(h2("3. Working from Data") +
    p("Sometimes you are given a table of measurements instead of a line. Take logarithms of the given relationship to decide what to plot, work out the new values, check that the points lie close to a line, and then use two well-separated points to find the gradient and the intercept.") +
    worked(3, p("In an experiment, a ball is dropped from rest and the time t seconds it takes to fall a distance d metres is measured. It is suggested that t = kd<sup>n</sup>.") +
              table(["d (m)", "t (s)", "ln d", "ln t"], [
                  ["0.5", "0.319", "−0.693", "−1.143"],
                  ["1.0", "0.452", "0.000", "−0.794"],
                  ["1.5", "0.553", "0.405", "−0.592"],
                  ["2.0", "0.639", "0.693", "−0.448"],
                  ["3.0", "0.782", "1.099", "−0.246"]]) +
              p("(a) Explain why plotting ln t against ln d tests the suggestion. (b) Using the first and last points, find n and k. (c) Estimate the time taken to fall 5 m."),
           p("(a) ln t = n ln d + ln k, which has the form Y = mX + c with Y = ln t and X = ln d. If the suggestion is right, the points lie on a straight line. Figure 7.4 shows that they do.") +
           p("(b) n = (−0.246 − (−1.143))/(1.099 − (−0.693)) = 0.897/1.792 = 0.501, so <strong>n ≈ 0.50</strong>.") +
           p("ln k = −1.143 − 0.5006 × (−0.693) = −0.796, so <strong>k = e<sup>−0.796</sup> = 0.451</strong> (3 s.f.).") +
           p("(c) t = 0.451 × 5<sup>0.5</sup> = <strong>1.01 s</strong> (3 s.f.).") +
           p("Check: for free fall from rest, d = ½gt<sup>2</sup> gives t = √(2/9.81) × d<sup>0.5</sup> = 0.452d<sup>0.5</sup>, which agrees closely.", "color:#4A5568;")) +
    fig("fig7-4-free-fall-data.png", 4, "The five points (ln d, ln t) from the table lie very close to the line through the first and last points, so t = kd<sup>n</sup> is a good model. The gradient is about 0.50 and the intercept about −0.796.",
        "Five data points of ln t against ln d lying close to a straight line through the end points (minus 0.693, minus 1.143) and (1.099, minus 0.246). Gradient about 0.50, intercept about minus 0.796.") +
    note("Take care", "Use two points that are far apart. Points close together magnify the effect of rounding in the logarithms."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The intercept on the ln y axis is k.&rdquo;",
     "The intercept is ln k. An intercept of 2.2 means k = e<sup>2.2</sup> = 9.03 (or k = 10<sup>2.2</sup> if the axes use log<sub>10</sub>)."),
    ("&ldquo;For y = k(a<sup>x</sup>), plot ln y against ln x, and the gradient is a.&rdquo;",
     "x is an index, so taking logs gives x ln a, which is linear in x. Plot ln y against x; the gradient is ln a, so a = e<sup>gradient</sup>.")])

apps = applications([
    ("Planetary orbits", "Kepler found that the square of a planet's orbital period is proportional to the cube of its distance from the Sun. On a graph of ln T against ln r the planets lie on a line of gradient 1.5."),
    ("Biology", "An animal's resting metabolic rate is roughly proportional to (body mass)<sup>0.75</sup>. The exponent 0.75 was found as the gradient of a log&ndash;log graph covering animals from mice to elephants."),
    ("Radioactive decay", "Count rates follow N = N<sub>0</sub>e<sup>−λt</sup>. A graph of ln N against t is a straight line with gradient −λ, from which the half-life ln 2/λ is found."),
    ("Population growth", "Bacteria in a culture grow as N = k(a<sup>t</sup>). The gradient of ln N against t gives ln a, so the growth factor per hour can be read even from scattered data.")])

summ = summary([
    "<strong>y = kx<sup>n</sup></strong>: plot ln y against ln x. Gradient = n, intercept = ln k.",
    "<strong>y = k(a<sup>x</sup>)</strong>: plot ln y against x. Gradient = ln a, intercept = ln k.",
    "Convert back: k = e<sup>intercept</sup> and a = e<sup>gradient</sup> (or 10<sup>…</sup> when log<sub>10</sub> is used).",
    "Find the gradient from two given points, then substitute one point to find the intercept; check with the other point.",
    "With data, use two well-separated points, and say why a straight line confirms the model."])

kt = key_terms("2.2: Logarithmic and Exponential Functions", [
    ["Logarithm", "log<sub>a</sub> y is the power to which a must be raised to give y: y = a<sup>x</sup> ⇔ x = log<sub>a</sub> y (a &gt; 0, a ≠ 1, y &gt; 0)."],
    ["Base", "The number a in a<sup>x</sup> or log<sub>a</sub> x."],
    ["Laws of logarithms", "log(xy) = log x + log y; log(x/y) = log x − log y; log(x<sup>k</sup>) = k log x."],
    ["e", "The irrational constant 2.718 28…, the base of natural logarithms."],
    ["Exponential function", "The function e<sup>x</sup>. y = e<sup>kx</sup> passes through (0, 1), is always positive and shows growth for k &gt; 0 and decay for k &lt; 0."],
    ["Natural logarithm", "ln x = log<sub>e</sub> x, defined for x &gt; 0."],
    ["Inverse functions", "e<sup>x</sup> and ln x undo each other; their graphs are reflections in the line y = x."],
    ["Asymptote", "A line that a graph approaches but never reaches, such as y = 0 for y = e<sup>x</sup> and x = 0 for y = ln x."],
    ["Exponential equation or inequality", "One in which the unknown appears in an index; it is solved by taking logarithms of both sides."],
    ["Linear form", "A relationship rewritten as Y = mX + c, for example ln y = n ln x + ln k, so that its graph is a straight line."],
    ["Gradient and intercept", "The constants m and c in Y = mX + c; they give the unknown constants of the original relationship."]])

prac = practice([
    (p("The variables x and y satisfy y = 4x<sup>3</sup>. State what should be plotted to obtain a straight line, and give the gradient and the exact intercept of that line."),
     "ln y against ln x; gradient 3; intercept ln 4"),
    (p("The variables x and y satisfy y = kx<sup>n</sup>. The graph of ln y against ln x is a straight line through (0.5, 2.6) and (2.5, 5.0). Find n and k, giving k correct to 3 significant figures."),
     "n = 1.2, k = e<sup>2</sup> = 7.39"),
    (p("The variables x and y satisfy y = k(a<sup>x</sup>). The graph of ln y against x is a straight line through (2, 3.0) and (6, 1.4). Find a and k, correct to 3 significant figures."),
     "a = e<sup>−0.4</sup> = 0.670, k = e<sup>3.8</sup> = 44.7"),
    (p("The graph of log<sub>10</sub> y against log<sub>10</sub> x is a straight line with gradient −1.5 and intercept 1.2. Express y in terms of x, and find x when y = 2, correct to 3 significant figures."),
     "y = 15.8x<sup>−1.5</sup> (k = 10<sup>1.2</sup>); x = 3.97"),
    (p("The table shows values of x and y that are believed to satisfy y = k(a<sup>x</sup>).") +
     table(["x", "1", "2", "3", "4", "5"], [["y", "4.64", "6.73", "9.76", "14.1", "20.5"]]) +
     p("Using the values of ln y at x = 1 and x = 5, find a and k correct to 3 significant figures."),
     "a = 1.45, k = 3.20")])

book = bookrefs([
    dict(section="Chapter 2 Logarithms and exponentials: &ldquo;Modelling curves&rdquo;", pages="30&ndash;34",
         examples="Example 2.4 (page 31); Example 2.5 (page 32); Example 2.6 (page 33)", keypoints="Chapter 2 Key Points (page 50)",
         exercise="Exercise 2B (pages 35&ndash;38); Exercise 2C, questions 7, 11 and 13 (pages 47&ndash;49)")])
res = resources(book, "2.2", "23")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, kt, prac, res, end_badge(N),
         coming_next("Topic 2.2 Quiz: Logarithmic and Exponential Functions",
                     "Test yourself on logarithms, e<sup>x</sup> and ln x, exponential equations and inequalities, and linear form before you start trigonometry.")]
HTML = lesson(N, "Reducing Relationships to Linear Form", "Topic 2.2: Logarithmic and Exponential Functions &middot; Lesson 7", parts)

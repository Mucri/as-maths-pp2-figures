import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 19
FOLD = "p2-lesson19-locating-roots"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 19.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.6 Numerical solution of equations", num="2.6", page="25",
    rows=[("locate approximately a root of an equation, by means of graphical considerations and/or searching for a sign change",
           "e.g. finding a pair of consecutive integers between which a root lies.")],
    extra_note="This lesson covers the first bullet of Section 2.6. Sequences of approximations and iteration are Lesson 20.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["sketching graphs of polynomials, e<sup>x</sup>, ln x and the trigonometric functions (Paper 1 and Lessons 6 and 8)",
        "the idea that the roots of f(x) = g(x) are the x-coordinates of the points where y = f(x) and y = g(x) meet (Paper 1, Section 1.2)",
        "using a calculator in radian mode (Paper 1, Section 1.4)",
        "rounding to a given number of decimal places or significant figures (prior knowledge)"]))

intro = card(h2("Introduction") +
    p("Some equations, such as x + ln x = 3 or e<sup>x</sup> = 4 − x<sup>2</sup>, cannot be solved with algebra. You can still find their roots to any accuracy you like, using <strong>numerical methods</strong>.") +
    p("The first step is always to <strong>locate</strong> a root: decide how many roots there are and find a small interval that contains each one. This lesson shows two tools for this: a sketch, which tells you how many roots there are and roughly where, and the <strong>sign-change method</strong>, which traps a root between two numbers. Lesson 20 then uses iteration to pin the root down."))

s1 = card(h2("1. Locating Roots with a Sketch") +
    p("Rearrange f(x) = 0 into the form g(x) = h(x), where both sides are graphs you can sketch. The number of intersections is the number of roots, and their positions give rough values.") +
    worked(1, p("(a) By sketching suitable graphs, show that the equation x + ln x = 3 has exactly one root. (b) Find the pair of consecutive integers between which the root lies."),
           p("(a) Write the equation as ln x = 3 − x. y = ln x is increasing and y = 3 − x is decreasing, so they cross exactly once (Figure 19.1).") +
           p("(b) Let f(x) = x + ln x − 3. f(2) = 2 + ln 2 − 3 = −0.307 &lt; 0 and f(3) = ln 3 = 1.099 &gt; 0.") +
           p("f is continuous for x &gt; 0 and changes sign, so <strong>the root lies between 2 and 3</strong>.")) +
    fig("fig19-1-one-root.png", 1, "y = ln x and y = 3 − x, drawn from their equations, meet exactly once, at x ≈ 2.21. So x + ln x = 3 has exactly one root.",
        "Graphs of the increasing curve y = ln x and the decreasing line y = 3 minus x, crossing once at about x = 2.21."))

s2 = card(h2("2. The Sign-Change Method") +
    formula("If f is continuous on [a, b] and f(a) and f(b) have opposite signs, then f(x) = 0 has a root between a and b.",
            "This method is not in MF19. Always state that f is continuous and that the signs differ.") +
    p("A continuous graph cannot get from below the x-axis to above it without crossing it. Write the working as: f(a) = … &lt; 0, f(b) = … &gt; 0, sign change and f continuous, so there is a root in (a, b).") +
    worked(2, p("Show that the equation e<sup>x</sup> = 4 − x<sup>2</sup> has two roots, and find the consecutive integers between which each lies."),
           p("A sketch of y = e<sup>x</sup> and y = 4 − x<sup>2</sup> shows two intersections, one with x &lt; 0 and one with x &gt; 0.") +
           p("Let f(x) = e<sup>x</sup> + x<sup>2</sup> − 4. f(1) = −0.282 &lt; 0 and f(2) = 7.389 &gt; 0, so <strong>one root lies between 1 and 2</strong>.") +
           p("f(−2) = 0.135 &gt; 0 and f(−1) = −2.632 &lt; 0, so <strong>the other lies between −2 and −1</strong>.") +
           p("For comparison, the roots are 1.058 and −1.965 to 3 decimal places.", "color:#4A5568;")))

s3 = card(h2("3. When a Sign Change Misleads") +
    p("The method needs a <strong>continuous</strong> function. Check for two traps:") +
    table(["Problem", "Example"], [
        ["A sign change with no root: f has an asymptote in the interval", "f(x) = 1/(x − 2) on [1, 3]: f(1) = −1, f(3) = 1, but 1/(x − 2) is never 0"],
        ["A root with no sign change: the graph touches the axis, or two roots are close together", "f(x) = (x − 1)<sup>2</sup> on [0, 2]: f(0) = f(2) = 1, but x = 1 is a root"]]) +
    fig("fig19-2-asymptote.png", 2, "y = 1/(x − 2), drawn from its equation, changes sign between x = 1 and x = 3 because of the asymptote x = 2, not because of a root.",
        "Graph of y = 1 over (x minus 2) with a dashed vertical asymptote at x = 2; the point (1, minus 1) is below the axis and (3, 1) is above it, but the curve never crosses the x-axis.") +
    worked(3, p("Explain why the sign-change method cannot be used to show that tan x = 0 has a root between x = 1.5 and x = 1.7."),
           p("tan 1.5 = 14.1 &gt; 0 and tan 1.7 = −7.70 &lt; 0, so there is a sign change.") +
           p("But tan x has an asymptote at x = π/2 ≈ 1.571, which lies in the interval. The function is not continuous there, so the sign change does <strong>not</strong> show a root. (In fact tan x = 0 has no root in this interval.)")))

s4 = card(h2("4. Showing a Root Is Correct to a Given Accuracy") +
    p("To show that a root α is 2.09 correct to 2 decimal places, test the bounds of that rounding: α must lie between 2.085 and 2.095. If f changes sign between them, the root rounds to 2.09.") +
    worked(4, p("Show that the equation x<sup>3</sup> − 2x − 5 = 0 has a root α = 2.09 correct to 2 decimal places."),
           p("Let f(x) = x<sup>3</sup> − 2x − 5, which is continuous.") +
           p("f(2.085) = −0.106 &lt; 0 and f(2.095) = 0.005 &gt; 0.") +
           p("There is a sign change, so 2.085 &lt; α &lt; 2.095, and <strong>α = 2.09 to 2 decimal places</strong>.") +
           note("Take care", "Use the bounds 2.085 and 2.095, not 2.08 and 2.10. A sign change between 2.08 and 2.10 would allow α = 2.081, which rounds to 2.08.")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;f changes sign between a and b, so there must be a root there.&rdquo;",
     "Only if f is continuous on [a, b]. A function such as 1/(x − 2) or tan x can change sign across an asymptote without having a root."),
    ("&ldquo;f(a) and f(b) have the same sign, so there is no root between a and b.&rdquo;",
     "There could be two roots (the graph crosses down and back up), or the graph could just touch the axis. A sketch shows what is happening.")])

apps = applications([
    ("Finance", "The interest rate that makes an investment break even (the internal rate of return) is the root of an equation that usually cannot be solved algebraically. Banks locate it by sign changes."),
    ("Engineering", "The natural frequencies of a vibrating bridge or aircraft wing are roots of equations involving trigonometric and exponential functions, found numerically."),
    ("Computer graphics", "To draw where a light ray hits a curved surface, the computer must solve an equation for the point of contact, starting by locating a root between two values."),
    ("Science", "The temperature at which two processes balance, such as heating and cooling in a climate model, is found by searching for a change of sign in the difference between them.")])

summ = summary([
    "Sketch two graphs whose intersections give the roots: the sketch tells you how many roots there are.",
    "<strong>Sign-change rule:</strong> if f is continuous on [a, b] and f(a), f(b) have opposite signs, there is a root between a and b.",
    "Always state the values of f(a) and f(b), their signs, and that f is continuous.",
    "A sign change across an asymptote is not a root; a repeated root or two close roots may give no sign change.",
    "To show α = 2.09 to 2 d.p., check for a sign change between 2.085 and 2.095."])

prac = practice([
    (p("Show that the equation x<sup>3</sup> + x − 5 = 0 has a root between 1 and 2."),
     "f(1) = −3 &lt; 0, f(2) = 5 &gt; 0; f is continuous, so there is a root between 1 and 2"),
    (p("By sketching y = e<sup>−x</sup> and y = x, show that e<sup>−x</sup> = x has exactly one root. Show that the root lies between 0.5 and 0.6."),
     "One decreasing and one increasing graph meet once; f(x) = e<sup>−x</sup> − x: f(0.5) = 0.107 &gt; 0, f(0.6) = −0.051 &lt; 0"),
    (p("Show that the equation 2 sin x = x has a root between 1.8 and 2.0, where x is in radians."),
     "f(x) = 2 sin x − x: f(1.8) = 0.148 &gt; 0, f(2.0) = −0.181 &lt; 0"),
    (p("The function f(x) = 1/(x − 3) + 2 is evaluated at x = 2.9 and x = 3.1. Explain why the sign change does not prove a root lies between 2.9 and 3.1."),
     "f(2.9) = −8 and f(3.1) = 12, but f has an asymptote at x = 3, so it is not continuous on the interval; its only root is x = 2.5"),
    (p("Show that the positive root of x<sup>4</sup> − 3x − 1 = 0 is 1.54 correct to 2 decimal places."),
     "f(1.535) = −0.053 &lt; 0, f(1.545) = 0.063 &gt; 0, so 1.535 &lt; α &lt; 1.545")])

book = bookrefs([
    dict(section="Chapter 6 Numerical solution of equations: &ldquo;Interval estimation &ndash; change-of-sign methods&rdquo; (decimal search, interval bisection, problems with change-of-sign methods)", pages="137&ndash;141",
         keypoints="Chapter 6 Key Points 1&ndash;2 (page 151)", exercise="Exercise 6A (pages 141&ndash;142)")])
res = resources(book, "2.6", "25")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 20: Iterative Methods",
                     "You will use a formula x<sub>n + 1</sub> = F(x<sub>n</sub>) to generate a sequence of approximations that homes in on a root, and see why some iterations fail.")]
HTML = lesson(N, "Locating Roots", "Topic 2.6: Numerical Solution of Equations &middot; Lesson 19", parts)

import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 20
FOLD = "p2-lesson20-iterative-methods"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 20.%d" % k, cap, alt)

obj = objectives([dict(
    name="2.6 Numerical solution of equations", num="2.6", page="25",
    rows=[("understand the idea of, and use the notation for, a sequence of approximations which converges to a root of an equation", ""),
          ("understand how a given simple iterative formula of the form x<sub>n + 1</sub> = F(x<sub>n</sub>) relates to the equation being solved, and use a given iteration, or an iteration based on a given rearrangement of an equation, to determine a root to a prescribed degree of accuracy",
           "Knowledge of the condition for convergence is not included, but an understanding that an iteration may fail to converge is expected.")],
    extra_note="This lesson covers the second and third bullets of Section 2.6. It completes Section 2.6 and the Paper 2 content.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["locating a root by a sketch or a sign change (Lesson 19)",
        "rearranging equations, including with e<sup>x</sup>, ln x and the trigonometric functions (Lessons 5, 6 and 8)",
        "the ANS key (or equivalent) on your calculator",
        "rounding to a given number of decimal places (prior knowledge)"]))

intro = card(h2("Introduction") +
    p("Lesson 19 trapped a root between two numbers. To find it to 3 or 4 decimal places, you could keep halving the interval, but that is slow. <strong>Iteration</strong> is faster: you rearrange the equation into the form x = F(x), make a first guess x<sub>1</sub>, and feed each answer back into F.") +
    p("If all goes well, the numbers x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>, … get closer and closer to the root. But not every rearrangement works, and you need to recognise when an iteration is failing."))

s1 = card(h2("1. Sequences of Approximations") +
    formula("x<sub>n + 1</sub> = F(x<sub>n</sub>)",
            "Start from x<sub>1</sub>, then x<sub>2</sub> = F(x<sub>1</sub>), x<sub>3</sub> = F(x<sub>2</sub>), and so on. Not in MF19.") +
    p("If the sequence <strong>converges</strong> to a limit α, then taking the limit of both sides gives α = F(α). So α is a root of the equation x = F(x), which is a rearrangement of the original equation f(x) = 0.") +
    p("On a calculator: type x<sub>1</sub> and press =, then type F with ANS in place of x, and press = repeatedly.") +
    worked(1, p("(a) Show that the equation x<sup>3</sup> + x − 5 = 0 can be written as x = ∛(5 − x). (b) Use the iteration x<sub>n + 1</sub> = ∛(5 − x<sub>n</sub>) with x<sub>1</sub> = 1.5 to find the root correct to 3 decimal places."),
           p("(a) x<sup>3</sup> = 5 − x, so x = ∛(5 − x).") +
           p("(b) x<sub>2</sub> = 1.51829, x<sub>3</sub> = 1.51564, x<sub>4</sub> = 1.51603, x<sub>5</sub> = 1.51597, x<sub>6</sub> = 1.51598.") +
           p("x<sub>4</sub>, x<sub>5</sub> and x<sub>6</sub> all round to 1.516, so <strong>α = 1.516</strong> to 3 decimal places.") +
           p("This is the root located between 1 and 2 in Lesson 19, Question 1.", "color:#4A5568;")))

s2 = card(h2("2. How the Iteration Relates to the Equation") +
    p("An exam question often gives you the iteration and asks which equation its limit satisfies, or gives you an equation and asks you to show a rearrangement. In both cases, replace x<sub>n + 1</sub> and x<sub>n</sub> by x (or α) and rearrange.") +
    worked(2, p("The sequence defined by x<sub>n + 1</sub> = 3 − ln x<sub>n</sub>, with x<sub>1</sub> = 1.5, converges to α. (a) Find the equation satisfied by α. (b) Find α correct to 2 decimal places, showing the result of each iteration to 4 decimal places."),
           p("(a) α = 3 − ln α, which is <strong>α + ln α = 3</strong>: the equation of Lesson 19, Worked Example 1.") +
           p("(b) x<sub>2</sub> = 2.5945, x<sub>3</sub> = 2.0466, x<sub>4</sub> = 2.2838, x<sub>5</sub> = 2.1741, x<sub>6</sub> = 2.2234, x<sub>7</sub> = 2.2010, x<sub>8</sub> = 2.2111, x<sub>9</sub> = 2.2065, x<sub>10</sub> = 2.2086.") +
           p("x<sub>8</sub>, x<sub>9</sub> and x<sub>10</sub> all round to 2.21, so <strong>α = 2.21</strong> to 2 decimal places.") +
           p("Check with a sign change: f(x) = x + ln x − 3 gives f(2.205) = −0.004 &lt; 0 and f(2.215) = 0.010 &gt; 0.", "color:#4A5568;")) +
    fig("fig20-1-converging-cobweb.png", 1, "A cobweb diagram for x<sub>n + 1</sub> = 3 − ln x<sub>n</sub> from x<sub>1</sub> = 1.5, with the curves drawn from their equations. Each step goes vertically to y = 3 − ln x and then horizontally to y = x. The path spirals in to the root α ≈ 2.208.",
        "Graph of y = 3 minus ln x and the line y = x, crossing at about 2.208, with a red path of vertical and horizontal segments spiralling inwards towards the crossing point."))

s3 = card(h2("3. Working to a Required Accuracy") +
    p("Keep iterating until successive values agree when rounded to the accuracy asked for. Write down each iterate to at least one more decimal place than required.") +
    worked(3, p("Use the iteration x<sub>n + 1</sub> = ∛(x<sub>n</sub> + 3) with x<sub>1</sub> = 1.5 to find a root of x<sup>3</sup> − x − 3 = 0 correct to 3 decimal places. Confirm your answer with a sign change."),
           p("x<sub>2</sub> = 1.65096, x<sub>3</sub> = 1.66922, x<sub>4</sub> = 1.67140, x<sub>5</sub> = 1.67166, x<sub>6</sub> = 1.67170, x<sub>7</sub> = 1.67170.") +
           p("x<sub>6</sub> and x<sub>7</sub> agree to 3 decimal places: <strong>α = 1.672</strong>.") +
           p("Check: f(x) = x<sup>3</sup> − x − 3 gives f(1.6715) = −0.0015 &lt; 0 and f(1.6725) = 0.0059 &gt; 0, so 1.6715 &lt; α &lt; 1.6725.", "color:#4A5568;")) +
    note("Staircase or cobweb", "When the iterates approach the root from one side, the diagram is a <strong>staircase</strong>. When they jump from side to side, as in Figure 20.1, it is a <strong>cobweb</strong>. Either kind can converge."))

s4 = card(h2("4. When Iteration Fails") +
    p("Not every rearrangement converges, even with a starting value very close to the root. You do not need to know the condition for convergence in Paper 2, but you must recognise failure: the iterates move away from the root, jump about without settling, or become undefined.") +
    worked(4, p("The equation x + ln x = 3 can also be rearranged as x = e<sup>3 − x</sup>. Use x<sub>n + 1</sub> = e<sup>3 − x<sub>n</sub></sup> with x<sub>1</sub> = 2.2 and describe what happens."),
           p("x<sub>2</sub> = 2.2255, x<sub>3</sub> = 2.1694, x<sub>4</sub> = 2.2947, x<sub>5</sub> = 2.0245, x<sub>6</sub> = 2.6524, x<sub>7</sub> = 1.4157.") +
           p("Although x<sub>1</sub> = 2.2 is within 0.01 of the root, the iterates move further and further away. <strong>This iteration does not converge</strong>; use a different rearrangement, such as the one in Worked Example 2.")) +
    fig("fig20-2-diverging-cobweb.png", 2, "A cobweb diagram for x<sub>n + 1</sub> = e<sup>3 − x<sub>n</sub></sup> from x<sub>1</sub> = 2.2, drawn from the equations. The curve is steep where it meets y = x, and the path spirals outwards, away from α ≈ 2.208.",
        "Graph of y = e to the power 3 minus x, which is steep, and the line y = x crossing at about 2.208, with a red path of vertical and horizontal segments spiralling outwards away from the crossing point."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;If my starting value is close to the root, the iteration must converge.&rdquo;",
     "Worked Example 4 starts within 0.01 of the root and still moves away. Whether an iteration converges depends on the rearrangement, not just the starting value."),
    ("&ldquo;As soon as one iterate rounds to the answer I expect, I can stop.&rdquo;",
     "Stop only when successive iterates agree to the required accuracy, and give them to more decimal places than required. If in doubt, confirm with a sign change at the rounding bounds.")])

apps = applications([
    ("Calculators and computers", "Calculators find square roots and solve equations by iteration. The method used for √a, x<sub>n + 1</sub> = ½(x<sub>n</sub> + a/x<sub>n</sub>), was known in ancient Babylon."),
    ("Economics", "Models of markets settle into a balance (an equilibrium) by a kind of iteration: each period's prices depend on the last, until the values stop changing."),
    ("Engineering", "Software that designs structures solves thousands of equations at once by iteration, repeating until the forces balance to the accuracy needed."),
    ("Weather forecasting", "Forecast models step the atmosphere forward in time using formulas of the form new state = F(old state), the same idea as x<sub>n + 1</sub> = F(x<sub>n</sub>).")])

summ = summary([
    "An iteration x<sub>n + 1</sub> = F(x<sub>n</sub>) generates a sequence x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>, …",
    "If it converges to α, then <strong>α = F(α)</strong>, so α is a root of the rearranged equation x = F(x).",
    "Iterate until successive values agree to the required accuracy; record each to extra decimal places.",
    "Confirm a root to a given accuracy with a sign change at the rounding bounds.",
    "Staircase: iterates approach from one side. Cobweb: iterates alternate sides.",
    "Some rearrangements do not converge, even from a good starting value; then try another rearrangement."])

kt = key_terms("2.6: Numerical Solution of Equations", [
    ["Root", "A value of x that satisfies f(x) = 0."],
    ["Sign-change method", "If f is continuous on [a, b] and f(a), f(b) have opposite signs, there is a root between a and b."],
    ["Continuous function", "A function whose graph has no breaks, jumps or asymptotes on the interval."],
    ["Iteration", "Repeatedly applying a formula x<sub>n + 1</sub> = F(x<sub>n</sub>) to generate a sequence of approximations."],
    ["Converge", "A sequence converges to α if its terms get as close to α as you like."],
    ["Diverge", "A sequence diverges if it does not converge; its terms move away or never settle."],
    ["Staircase diagram", "A diagram for an iteration whose terms approach the root from one side."],
    ["Cobweb diagram", "A diagram for an iteration whose terms alternate either side of the root."]])

prac = practice([
    (p("(a) Show that the iteration x<sub>n + 1</sub> = ∛(2x<sub>n</sub> + 7) can be used to solve x<sup>3</sup> − 2x − 7 = 0. (b) Starting with x<sub>1</sub> = 2, find the root correct to 3 decimal places."),
     "(a) x = ∛(2x + 7) ⇔ x<sup>3</sup> = 2x + 7 &nbsp; (b) 2.22398, 2.25377, 2.25767, 2.25818, 2.25825, … root 2.258"),
    (p("Use the iteration x<sub>n + 1</sub> = e<sup>−x<sub>n</sub></sup> with x<sub>1</sub> = 0.5 to find the root of e<sup>−x</sup> = x correct to 2 decimal places."),
     "0.6065, 0.5452, 0.5797, 0.5601, 0.5712, 0.5649, 0.5684, 0.5664, 0.5676, … root 0.57"),
    (p("The equation x<sup>2</sup> − 5x + 2 = 0 is rearranged as x = (x<sup>2</sup> + 2)/5. (a) Use the iteration x<sub>n + 1</sub> = (x<sub>n</sub><sup>2</sup> + 2)/5 with x<sub>1</sub> = 0 to find a root correct to 3 decimal places. (b) Describe what happens with x<sub>1</sub> = 5."),
     "(a) 0.4, 0.432, 0.43732, 0.43825, 0.43841, 0.43844, … root 0.438 &nbsp; (b) 5.4, 6.232, 8.168, 13.742, …: the iteration diverges and does not find the other root, 4.562"),
    (p("The sequence x<sub>n + 1</sub> = 1 + 1/x<sub>n</sub>, with x<sub>1</sub> = 1, converges to α. Find the equation satisfied by α, and hence find α exactly."),
     "α = 1 + 1/α, so α<sup>2</sup> − α − 1 = 0 and α = (1 + √5)/2 (positive root)"),
    (p("Use the iteration x<sub>n + 1</sub> = cos x<sub>n</sub>, with x<sub>1</sub> = 1 and x in radians, to find the root of x = cos x correct to 2 decimal places."),
     "0.5403, 0.8576, 0.6543, 0.7935, 0.7014, 0.7640, 0.7221, 0.7504, 0.7314, 0.7442, 0.7356, 0.7414, 0.7375, 0.7401, 0.7384, 0.7396, … root 0.74")])

book = bookrefs([
    dict(section="Chapter 6 Numerical solution of equations: &ldquo;Fixed-point iteration&rdquo; (including the choice of F(x) and convergence)", pages="142&ndash;148",
         keypoints="Chapter 6 Key Points 3&ndash;4 (page 151)", exercise="Exercise 6B (pages 148&ndash;151)")])
res = resources(book, "2.6", "25")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, kt, prac, res, end_badge(N),
         coming_next("Topic 2.6 Quiz: Numerical Solution of Equations",
                     "Test yourself on locating roots, sign changes and iteration. This is the last topic quiz of Paper 2.")]
HTML = lesson(N, "Iterative Methods", "Topic 2.6: Numerical Solution of Equations &middot; Lesson 20", parts)

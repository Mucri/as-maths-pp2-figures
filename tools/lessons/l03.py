import sys; sys.path.insert(0, '/home/claude/work')
from builder import *
N = 3
FOLD = "p2-lesson03-polynomial-division"
def fig(f, k, cap, alt): return figure(FOLD, f, "Figure 3.%d" % k, cap, alt, width=640)

obj = objectives([dict(
    name="2.1 Algebra", num="2.1", page="23",
    rows=[("divide a polynomial, of degree not exceeding 4, by a linear or quadratic polynomial, and identify the quotient and remainder (which may be zero)", "")],
    extra_note="This lesson covers the second bullet of Section 2.1. The modulus bullet was Lessons 1 and 2; the factor and remainder theorems are Lesson 4.")],
    p("Knowledge of Paper 1 (Pure Mathematics 1) is assumed (syllabus, page 23). For this lesson you need:") +
    ul(["expanding and simplifying products of brackets, such as (x − 2)(2x<sup>2</sup> + 5x − 3) (IGCSE)",
        "factorising quadratics (IGCSE and Paper 1, Section 1.1)",
        "the meaning of the degree (order) of a polynomial: the highest power of x (IGCSE)",
        "numerical long division, for example 7493 ÷ 23 (primary and lower secondary)"]))

intro = card(h2("Introduction") +
    p("When you divide 7493 by 23 you get 325 with 18 left over, and you can check the answer by working out 23 × 325 + 18 = 7493. Polynomials can be divided in exactly the same way, and the result is checked in exactly the same way.") +
    p("Dividing a polynomial by a simpler one is the main tool for factorising cubics and quartics, and it underlies the factor and remainder theorems in Lesson 4. In Paper 2 the polynomial being divided has degree at most 4, and the divisor is linear, such as x − 2 or 2x + 3, or quadratic, such as x<sup>2</sup> + x − 1.") +
    p("By the end of this lesson you will be able to set out a long division clearly, deal with missing powers, divide by a quadratic, and use the division identity to check your work or to find unknown constants."))

s1 = card(h2("1. The Language of Division") +
    p("Dividing a polynomial f(x) by a divisor d(x) produces a <strong>quotient</strong> q(x) and a <strong>remainder</strong> r(x). They are linked by an identity, true for every value of x.") +
    formula("f(x) ≡ d(x) × q(x) + r(x)",
            "The degree of the remainder is less than the degree of the divisor. Not in the MF19 formula list: learn it.") +
    table(["Divisor d(x)", "Remainder r(x)", "Example"], [
        ["linear (degree 1), e.g. x − 2", "a constant (possibly 0)", "r(x) = 5"],
        ["quadratic (degree 2), e.g. x<sup>2</sup> + x − 1", "Ax + B (linear or constant)", "r(x) = 4x + 1"]]) +
    p("If the remainder is zero, d(x) is a <strong>factor</strong> of f(x). The degree of the quotient is the degree of f(x) minus the degree of d(x): a quartic divided by a quadratic gives a quadratic quotient."))

s2 = card(h2("2. Dividing by a Linear Polynomial") +
    p("Long division repeats one cycle until the remainder has lower degree than the divisor:") +
    ul(["<strong>Divide</strong> the leading term of what is left by the leading term of the divisor. Write the result in the quotient.",
        "<strong>Multiply</strong> the whole divisor by that term.",
        "<strong>Subtract</strong> the product, and bring down the remaining terms."]) +
    p("Keep every power in its own column so that like terms line up.") +
    fig("fig3-1-linear-divisor.png", 1, "Long division of 2x<sup>3</sup> + x<sup>2</sup> − 13x + 6 by x − 2. Each grey row is the divisor times the latest quotient term, and it is subtracted from the row above it.",
        "A long division layout. The divisor x - 2 is on the left and the dividend 2x cubed + x squared - 13x + 6 is under the bar. The quotient 2x squared + 5x - 3 is above the bar. Three subtraction steps end with remainder 0.") +
    worked(1, p("Divide 2x<sup>3</sup> + x<sup>2</sup> − 13x + 6 by (x − 2), and hence factorise the cubic completely."),
           p("<strong>Step 1.</strong> 2x<sup>3</sup> ÷ x = 2x<sup>2</sup>. Then 2x<sup>2</sup>(x − 2) = 2x<sup>3</sup> − 4x<sup>2</sup>; subtracting leaves 5x<sup>2</sup> − 13x + 6.") +
           p("<strong>Step 2.</strong> 5x<sup>2</sup> ÷ x = 5x. Then 5x(x − 2) = 5x<sup>2</sup> − 10x; subtracting leaves −3x + 6.") +
           p("<strong>Step 3.</strong> −3x ÷ x = −3. Then −3(x − 2) = −3x + 6; subtracting leaves 0.") +
           p("Quotient <strong>2x<sup>2</sup> + 5x − 3</strong>, remainder <strong>0</strong>, so (x − 2) is a factor.") +
           p("Factorising the quotient: 2x<sup>2</sup> + 5x − 3 = (2x − 1)(x + 3), so <strong>2x<sup>3</sup> + x<sup>2</sup> − 13x + 6 = (x − 2)(2x − 1)(x + 3)</strong>.") +
           p("Check: at x = 1 the cubic is 2 + 1 − 13 + 6 = −4, and (−1)(1)(4) = −4.", "color:#4A5568;")) +
    h3("Missing powers") +
    p("If a power of x is missing from the polynomial being divided, write it in with a zero coefficient, for example x<sup>4</sup> + 0x<sup>3</sup> − 3x<sup>2</sup> + 2x + 5. Without the placeholder, terms drift into the wrong columns.") +
    fig("fig3-2-missing-power.png", 2, "Dividing x<sup>4</sup> − 3x<sup>2</sup> + 2x + 5 by x + 2, with 0x<sup>3</sup> written in as a placeholder. The remainder is 5.",
        "A long division layout for x to the 4 + 0x cubed - 3x squared + 2x + 5 divided by x + 2. The quotient is x cubed - 2x squared + x and the final remainder is 5.") +
    worked(2, p("Find the quotient and remainder when x<sup>4</sup> − 3x<sup>2</sup> + 2x + 5 is divided by (x + 2)."),
           p("Write the dividend as x<sup>4</sup> + 0x<sup>3</sup> − 3x<sup>2</sup> + 2x + 5 and divide (Figure 3.2).") +
           p("x<sup>4</sup> ÷ x = x<sup>3</sup>, leaving −2x<sup>3</sup> − 3x<sup>2</sup> + 2x + 5. Then −2x<sup>3</sup> ÷ x = −2x<sup>2</sup>, leaving x<sup>2</sup> + 2x + 5. Then x<sup>2</sup> ÷ x = x, leaving 0x + 5.") +
           p("Quotient <strong>x<sup>3</sup> − 2x<sup>2</sup> + x</strong>, remainder <strong>5</strong>.") +
           p("Check with the identity at x = 1: (1 + 2)(1 − 2 + 1) + 5 = 5, and 1 − 3 + 2 + 5 = 5.", "color:#4A5568;")) +
    note("Take care", "Subtracting a negative term is where most errors happen: (−3x<sup>2</sup>) − (−4x<sup>2</sup>) = +x<sup>2</sup>. Put brackets round the product in your head before subtracting."))

s3 = card(h2("3. Dividing by a Quadratic Polynomial") +
    p("The method is the same, but each product has three terms and the process stops when what is left is linear or constant. The remainder then has the form Ax + B.") +
    fig("fig3-3-quadratic-divisor.png", 3, "Dividing x<sup>4</sup> + 2x<sup>3</sup> − 2x<sup>2</sup> + x + 3 by x<sup>2</sup> + x − 1. The division stops at 4x + 1 because its degree is less than 2.",
        "A long division layout with divisor x squared + x - 1. The quotient is x squared + x - 2 and the remainder, in red, is 4x + 1.") +
    worked(3, p("Find the quotient and remainder when x<sup>4</sup> + 2x<sup>3</sup> − 2x<sup>2</sup> + x + 3 is divided by x<sup>2</sup> + x − 1."),
           p("x<sup>4</sup> ÷ x<sup>2</sup> = x<sup>2</sup>; subtract x<sup>2</sup>(x<sup>2</sup> + x − 1) = x<sup>4</sup> + x<sup>3</sup> − x<sup>2</sup>, leaving x<sup>3</sup> − x<sup>2</sup> + x + 3.") +
           p("x<sup>3</sup> ÷ x<sup>2</sup> = x; subtract x<sup>3</sup> + x<sup>2</sup> − x, leaving −2x<sup>2</sup> + 2x + 3.") +
           p("−2x<sup>2</sup> ÷ x<sup>2</sup> = −2; subtract −2x<sup>2</sup> − 2x + 2, leaving 4x + 1.") +
           p("Quotient <strong>x<sup>2</sup> + x − 2</strong>, remainder <strong>4x + 1</strong>.") +
           p("Check at x = 2: (4 + 2 − 1)(4 + 2 − 2) + (8 + 1) = 20 + 9 = 29, and 16 + 16 − 8 + 2 + 3 = 29.", "color:#4A5568;")))

s4 = card(h2("4. Using the Identity") +
    p("Because f(x) ≡ d(x)q(x) + r(x) holds for <strong>every</strong> x, you can expand the right-hand side and compare coefficients. This checks a division, and it finds unknown constants without any long division.") +
    worked(4, p("When x<sup>4</sup> + x<sup>3</sup> + ax + b is divided by x<sup>2</sup> + 1, the remainder is 3x − 2. Find the values of a and b."),
           p("Divide in the usual way (with 0x<sup>2</sup> placeholders). The quotient is x<sup>2</sup> + x − 1, and") +
           p("(x<sup>2</sup> + 1)(x<sup>2</sup> + x − 1) = x<sup>4</sup> + x<sup>3</sup> + x − 1.") +
           p("So x<sup>4</sup> + x<sup>3</sup> + ax + b ≡ (x<sup>2</sup> + 1)(x<sup>2</sup> + x − 1) + (a − 1)x + (b + 1), and the remainder is (a − 1)x + (b + 1).") +
           p("Comparing with 3x − 2: a − 1 = 3 and b + 1 = −2, so <strong>a = 4, b = −3</strong>.") +
           p("Check: x<sup>4</sup> + x<sup>3</sup> + 4x − 3 = (x<sup>2</sup> + 1)(x<sup>2</sup> + x − 1) + 3x − 2 expands correctly.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Identify the quotient and remainder&rdquo; means state both clearly at the end, for example &ldquo;quotient x<sup>2</sup> + x − 2, remainder 4x + 1&rdquo;. A remainder of 0 must still be stated."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;I can skip the missing x<sup>3</sup> term in x<sup>4</sup> − 3x<sup>2</sup> + 2x + 5.&rdquo;",
     "Write it as 0x<sup>3</sup>. Without the placeholder the −2x<sup>3</sup> from the first product has no column to go in, and later terms are subtracted from the wrong powers."),
    ("&ldquo;When dividing by a quadratic, the remainder is a number.&rdquo;",
     "The remainder only has to have degree less than 2, so in general it is <strong>linear</strong>, Ax + B, such as 4x + 1. Stop dividing when what is left has degree below 2.")])

apps = applications([
    ("Volumes of boxes", "A box has volume V = 2x<sup>3</sup> + x<sup>2</sup> − 13x + 6 cm<sup>3</sup> and length (x − 2) cm. Dividing gives the area of the cross-section, 2x<sup>2</sup> + 5x − 3 cm<sup>2</sup>."),
    ("Error-detecting codes", "Cyclic redundancy checks used in networks and storage treat a block of data as a polynomial and divide it by a fixed generator polynomial. The remainder is sent with the data and checked on arrival."),
    ("Simplifying rational functions", "Dividing first rewrites (x<sup>2</sup> + 3x + 5)/(x + 1) as x + 2 + 3/(x + 1), which shows its behaviour for large x: it is close to the line y = x + 2."),
    ("Factorising for engineering models", "A deflection or cost model given as a cubic is easier to analyse once one factor is known: dividing by it leaves a quadratic that can be solved directly.")])

summ = summary([
    "<strong>f(x) ≡ d(x)q(x) + r(x)</strong>, with the degree of r(x) less than the degree of d(x).",
    "A linear divisor leaves a constant remainder; a quadratic divisor leaves a remainder of the form Ax + B.",
    "Long division repeats <strong>divide, multiply, subtract</strong>, keeping each power in its own column.",
    "Write missing powers with a zero coefficient before dividing.",
    "A remainder of 0 means the divisor is a factor.",
    "Check a division by substituting a value of x into the identity, or by expanding it. The identity can also find unknown coefficients."])

prac = practice([
    (p("Find the quotient and remainder when x<sup>3</sup> + 2x<sup>2</sup> − 5x − 6 is divided by (x + 1). Hence factorise x<sup>3</sup> + 2x<sup>2</sup> − 5x − 6 completely."),
     "Quotient x<sup>2</sup> + x − 6, remainder 0. &nbsp;(x + 1)(x + 3)(x − 2)"),
    (p("Find the quotient and remainder when 2x<sup>3</sup> − 3x<sup>2</sup> + 4x + 1 is divided by (x − 2)."),
     "Quotient 2x<sup>2</sup> + x + 6, remainder 13"),
    (p("Divide x<sup>4</sup> − 16 by (x − 2), stating the quotient and remainder."),
     "Quotient x<sup>3</sup> + 2x<sup>2</sup> + 4x + 8, remainder 0"),
    (p("Find the quotient and remainder when 6x<sup>3</sup> + x<sup>2</sup> − 10x + 5 is divided by (2x + 3)."),
     "Quotient 3x<sup>2</sup> − 4x + 1, remainder 2"),
    (p("When x<sup>4</sup> + 3x<sup>3</sup> + px + q is divided by x<sup>2</sup> + x, the remainder is 4x + 7. Find the values of the constants p and q."),
     "p = 2, q = 7")])

book = bookrefs([dict(section="Chapter 1 Algebra: &ldquo;Operations with polynomials&rdquo;, division of polynomials", pages="5&ndash;6",
    examples="Example 1.4 (pages 5&ndash;6, three methods)", keypoints="Chapter 1 Key Points 1&ndash;2 (page 22)",
    exercise="Exercise 1A, questions 16&ndash;28 (page 7)")])
res = resources(book, "2.1", "23")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 4: The Factor and Remainder Theorems",
                     "You will find remainders and factors without long division, solve cubic equations and find unknown coefficients from given conditions.")]
HTML = lesson(N, "Polynomial Division", "Topic 2.1: Algebra &middot; Lesson 3", parts)

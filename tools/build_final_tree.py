#!/usr/bin/env python3
r"""Builds FinalTutor/tutor.json: MATH 2650 cumulative final (Professor Hu), watch app.

Node format and math markup: see tools/treelib.py.
Every answer here is checked by tools/verify_final.py (SymPy).

Run:  python3 tools/build_final_tree.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from treelib import Tree  # noqa: E402

T = Tree()
N = T.N


def problem(pid, title, tag, formula, answer, ans_body=None):
    """A problem with its answer hidden behind a tap (no hints on the problem screen)."""
    N(pid, title, tag, formula=formula, choices=[("Show answer", pid + "_ans")])
    N(pid + "_ans", "Answer", tag, formula=answer, body=ans_body)


# ================================================================ HOME
N("root", "MATH 2650 Final", "Final",
  choices=[
      ("Identify the method", "drill"),
      ("First-order equations", "m_first"),
      ("Higher-order linear", "m_higher"),
      ("Qualitative & numerical", "m_qual"),
      ("Systems", "m_sys"),
      ("Applications", "m_apps"),
      ("Previous exam problems", "exams"),
      ("Retest problems", "retest"),
      ("Mixed final practice", "final"),
      ("My mistakes", "mistakes"),
      ("Exam-day checklist", "checklist"),
      ("Formulas", "formulas"),
      ("Plan & status", "plan"),
  ])

# ================================================================ METHOD ID DRILL (Phase 1)
N("drill", "Identify the method", "Drill",
  body="Name the method before tapping. The answer says why.",
  choices=[(f"Equation {i}", f"d{i}") for i in range(1, 13)])

DRILL = [
    (r"$y' = x e^{−y} sin x$", "Separable: $y' = f(x) g(y)$ with $f = x sin x$, $g = e^{−y}$."),
    (r"$x y' + 2y = x^3$", r"Linear: divide by $x$, so $y' + \frac{2}{x} y = x^2$. Integrating factor $x^2$."),
    (r"$y' − y = x y^2$", r"Bernoulli with $n = 2$: let $u = y^{−1}$. Check $y = 0$."),
    (r"$(3x^2 + y cos x) dx + (sin x − 4y^3) dy = 0$", r"Exact: $M_y = cos x = N_x$."),
    (r"$y' = \frac{x − y}{x + y}$", r"Homogeneous: divide by $x$ to get $F(\frac{y}{x})$; let $y = ux$."),
    (r"$y y'' = 2(y')^2$", r"Reduction of order, $x$ missing: $p = y'$, $y'' = p \frac{dp}{dy}$."),
    (r"$x y'' + y' = 4x$", r"Reduction of order, $y$ missing: $p = y'$, $y'' = p'$, then a linear equation in $p$."),
    (r"$y'' − 4y' + 4y = \frac{e^{2x}}{x}$", r"Variation of parameters: $\frac{1}{x}$ is not a trial-solution family."),
    (r"$y''' − y' = 0$", r"Characteristic equation: $r^3 − r = 0$, roots $0, 1, −1$."),
    (r"$y'' + 9y = sin 3x$", r"Undetermined coefficients with duplication: $3i$ is a root, so $s = 1$."),
    (r"$x' = x(3 − x)$", r"Autonomous: equilibria $0$ (unstable) and $3$ (stable). Logistic."),
    (r"Find an ODE that $y = x e^{−x} + 5$ solves", r"Reverse characteristic: roots $−1$ twice and $0$, so $r(r + 1)^2$."),
]
for i, (eq, why) in enumerate(DRILL, 1):
    N(f"d{i}", f"Equation {i}", "Drill", formula=eq, choices=[("Show method", f"d{i}_ans")])
    N(f"d{i}_ans", "Method", "Drill", body=why)

# ================================================================ FIRST-ORDER (Exam 1)
N("m_first", "First-order equations", "Ex 1",
  choices=[
      ("Separable", "sep"),
      ("Linear (integrating factor)", "lin"),
      ("Bernoulli", "bern"),
      ("Exact", "exact"),
      ("Nonexact: integrating factor", "nonexact"),
      ("Homogeneous: y = ux", "homog"),
      ("Piecewise verification", "piece"),
      ("Existence & uniqueness", "exist"),
  ])

N("sep", "Separable", "Ex 1",
  formula=[r"$y' = f(x) g(y)$",
           r"$∫ \frac{dy}{g(y)} = ∫ f(x) dx + C$"],
  steps=[r"Separate $x$ and $y$.", r"Integrate both sides; add $C$ once.",
         r"Solve for $y$ if you can; apply any initial condition.",
         r"Check the roots of $g(y) = 0$: they're solutions lost by dividing."],
  warn="Don't forget y = 0 (or any root of g). Watch exponents when solving for y.",
  choices=[("Example", "sep_ex")])
N("sep_ex", "Examples", "Ex 1",
  formula=[r"$y' = 6x^2 y^4$: $−\frac{1}{3y^3} = 2x^3 + C$",
           r"  $y = (C − 6x^3)^{−1/3}$, and $y = 0$",
           r"$y' = 6x(1 + y^2)$, $y(0) = \sqrt{3}$:",
           r"  $arctan y = 3x^2 + C$, $C = \frac{π}{3}$",
           r"  $y = tan(3x^2 + \frac{π}{3})$"])

N("lin", "Linear (integrating factor)", "Ex 1",
  formula=[r"$y' + P(x) y = Q(x)$",
           r"$μ = e^{∫ P dx}$",
           r"$(μ y)' = μ Q$",
           r"$y = \frac{1}{μ} (∫ μ Q dx + C)$"],
  steps=[r"Put it in standard form: coefficient of $y'$ is 1.",
         r"$μ$ uses $P$ with its sign.",
         r"Integrate $μ Q$, add $C$, then divide every term by $μ$."],
  warn="Sign of P goes into μ. Divide the C term by μ too.",
  choices=[("Example", "lin_ex")])
N("lin_ex", "Example", "Ex 1",
  formula=[r"$y' + 2y = 6$: $μ = e^{2x}$",
           r"$(e^{2x} y)' = 6e^{2x}$",
           r"$e^{2x} y = 3e^{2x} + C$",
           r"$y = 3 + C e^{−2x}$"])

N("bern", "Bernoulli", "Ex 1",
  formula=[r"$y' + P y = Q y^n$",
           r"$u = y^{1−n}$",
           r"$u' + (1 − n) P u = (1 − n) Q$",
           r"$y = u^{1/(1−n)}$"],
  steps=[r"Read off $P$, $Q$ and $n$.",
         r"Substitute $u = y^{1−n}$; multiply both $P$ and $Q$ by $(1 − n)$.",
         r"Solve the linear equation in $u$.",
         r"Back-substitute. Include $±$ branches and check $y = 0$."],
  warn="It's not linear: the y^n term needs the substitution first.",
  choices=[("Exam 1 Q4", "e1q4"), ("Practice", "bern_ex")])
N("bern_ex", "Practice", "Ex 1",
  formula=[r"$y' + \frac{3}{x} y = 2x y^3$, $u = y^{−2}$",
           r"$u' − \frac{6}{x} u = −4x$, $μ = x^{−6}$",
           r"$(x^{−6} u)' = −4x^{−5}$",
           r"$u = x^2 + C x^6$",
           r"$y = ±(x^2 + C x^6)^{−1/2}$, and $y = 0$"])

N("exact", "Exact", "Ex 1",
  formula=[r"$M dx + N dy = 0$",
           r"Exact if $\frac{∂M}{∂y} = \frac{∂N}{∂x}$",
           r"$F = ∫ M dx + g(y)$",
           r"$F_y = N$ → $g'(y)$ → $g(y)$",
           r"Answer: $F(x, y) = C$"],
  steps=[r"$M$ goes with $dx$, $N$ with $dy$.",
         r"Check exactness first.",
         r"Integrate $M$ in $x$, add $g(y)$.",
         r"Differentiate in $y$, set equal to $N$, solve for $g$."],
  warn="Check exactness before using the method. An implicit answer is fine.",
  choices=[("Example", "exact_ex")])
N("exact_ex", "Example", "Ex 1",
  formula=[r"$(2xy + e^x) dx + (x^2 + 3y^2 − 4) dy = 0$",
           r"$M_y = 2x = N_x$",
           r"$F = x^2 y + e^x + g(y)$",
           r"$g'(y) = 3y^2 − 4$",
           r"$x^2 y + e^x + y^3 − 4y = C$"])

N("nonexact", "Nonexact: integrating factor", "Ex 1",
  formula=[r"If $\frac{M_y − N_x}{N}$ depends only on $x$:",
           r"  $μ(x) = e^{∫ \frac{M_y − N_x}{N} dx}$",
           r"If $\frac{N_x − M_y}{M}$ depends only on $y$:",
           r"  $μ(y) = e^{∫ \frac{N_x − M_y}{M} dy}$"],
  body="Multiply the whole equation by μ, then solve it as exact.",
  warn="Not confirmed for this final; review after the core topics.")

N("homog", "Homogeneous: y = ux", "Ex 1",
  formula=[r"$y' = F(\frac{y}{x})$",
           r"$u = \frac{y}{x}$,  $y = ux$,  $y' = u + x u'$",
           r"$x u' = F(u) − u$",
           r"$∫ \frac{du}{F(u) − u} = ∫ \frac{dx}{x}$"],
  steps=[r"Solve for $y'$; divide top and bottom by $x^2$.",
         r"Write everything in $u = \frac{y}{x}$.",
         r"Substitute $y' = u + x u'$ and separate.",
         r"Integrate. Split fractions: $\frac{1}{1 + u^2}$ gives arctan, $\frac{2u}{1 + u^2}$ gives ln.",
         r"Put $u = \frac{y}{x}$ back. Check constant-$u$ solutions."],
  warn="Copy the equation exactly (3y², not 3x²). Leave the answer implicit.",
  choices=[("Exam 1 Q3", "e1q3"), ("Practice", "homog_ex")])
N("homog_ex", "Practice", "Ex 1",
  formula=[r"$(2x^2 + xy + y^2) dx − x^2 dy = 0$",
           r"$u + x u' = 2 + u + u^2$",
           r"$\frac{du}{2 + u^2} = \frac{dx}{x}$",
           r"$\frac{1}{\sqrt{2}} arctan \frac{u}{\sqrt{2}} = ln |x| + C$",
           r"$y = \sqrt{2} x tan(\sqrt{2} ln |x| + C)$"])

N("piece", "Piecewise verification", "Ex 1",
  steps=[r"Check each open piece by differentiating and substituting.",
         r"With absolute values, use the sign of the piece: if $x < c$, $|x − c| = −(x − c)$.",
         r"At the junction, use the limit definition from each side.",
         r"Both one-sided derivatives must agree and satisfy the equation."],
  formula=[r"$y'(c^+) = \text{lim}_{h → 0^+} \frac{y(c + h) − y(c)}{h}$"],
  warn="Points were lost for not justifying the junction. Show both one-sided limits.",
  choices=[("Exam 1 Q1", "e1q1")])

N("exist", "Existence & uniqueness", "Ex 1",
  formula=[r"$y' = f(x, y)$: $f$ and $\frac{∂f}{∂y}$ continuous near $(x_0, y_0)$",
           r"  → a unique local solution",
           r"$y' + P y = Q$: $P$, $Q$ continuous on $I ∋ x_0$",
           r"  → a unique solution on all of $I$"],
  body="Higher-order linear: divide by the leading coefficient, find where every coefficient is continuous, and take the interval containing the initial point.")

# ================================================================ HIGHER-ORDER (Exams 2-3)
N("m_higher", "Higher-order linear", "Ex 2",
  choices=[
      ("Characteristic equation", "char"),
      ("Reverse characteristic", "rev"),
      ("Undetermined coefficients", "uc"),
      ("Variation of parameters", "vop"),
      ("Reduction of order (x or y missing)", "red"),
      ("Reduction with a known solution", "red_known"),
      ("Wronskian & Abel", "wron"),
  ])

N("char", "Characteristic equation", "Ex 2",
  formula=[r"$y^{(n)} → r^n$",
           r"Distinct real: $C_1 e^{r_1 x} + C_2 e^{r_2 x}$",
           r"Repeated: $(C_1 + C_2 x) e^{rx}$",
           r"Complex $a ± bi$: $e^{ax}(C_1 cos bx + C_2 sin bx)$",
           r"$r = \frac{−b ± \sqrt{b^2 − 4ac}}{2a}$"],
  steps=[r"Cubic: test integer roots (factors of the constant), then divide.",
         r"Negative discriminant means complex roots: $\sqrt{−n} = i\sqrt{n}$.",
         r"Count: $n$ roots with multiplicity, $n$ constants."],
  warn="A negative discriminant means complex roots, not a repeated real root.",
  choices=[("Exam 2 Q4", "e2q4")])

N("rev", "Reverse characteristic", "Ex 2",
  formula=[r"Constant → $r = 0$",
           r"Degree-$n$ polynomial → $r = 0$, multiplicity $n + 1$",
           r"$x^n e^{ax}$ → $r = a$, multiplicity $n + 1$",
           r"$x^n e^{ax} sin bx$ → $a ± bi$, each multiplicity $n + 1$"],
  steps=[r"List every term of the solution.",
         r"Write the root and multiplicity each one needs.",
         r"Multiply the factors; expand; $r^k → y^{(k)}$."],
  warn="Don't drop the constant term: it needs r = 0.",
  choices=[("Exam 2 Q3", "e2q3")])

N("uc", "Undetermined coefficients", "Ex 3",
  formula=[r"$y = y_c + y_p$",
           r"Triple $(m, r, k)$: $P_m(x) e^{rx} cos kx$ or $sin kx$",
           r"$s$ = multiplicity of $r + ki$ as a root",
           r"$y_p = x^s e^{rx}[A_m(x) cos kx + B_m(x) sin kx]$"],
  steps=[r"Move every $y$ term to the left.",
         r"Solve the homogeneous equation.",
         r"Write $(m, r, k)$; state $s$ and why.",
         r"Multiply the whole trial by $x^s$; differentiate, substitute, match."],
  warn="Write the justification: 'r = −2 has multiplicity 2, so s = 2.'",
  choices=[("Trial table", "uc_table"), ("Exam 3 Q4", "e3q4"), ("Trig examples", "uc_trig")])
N("uc_table", "Trial table", "Ex 3",
  formula=[r"Constant → $A$",
           r"$ax + b$ → $Ax + B$",
           r"$e^{ax}$ → $A e^{ax}$",
           r"$P_n(x) e^{ax}$ → $e^{ax}$ × full degree-$n$ polynomial",
           r"$sin bx$ or $cos bx$ → $A cos bx + B sin bx$",
           r"$e^{ax} sin bx$ → $e^{ax}(A cos bx + B sin bx)$",
           r"$P_n e^{ax} sin bx$ → $e^{ax}[P_n cos bx + Q_n sin bx]$"])
N("uc_trig", "Trig examples", "Ex 3",
  formula=[r"$y'' + 4y = 4 cos 2x$: $±2i$ are roots, $s = 1$",
           r"  $y_p = x(A cos 2x + B sin 2x)$, $A = 0$, $B = 1$",
           r"  $y = C_1 cos 2x + C_2 sin 2x + x sin 2x$",
           r"$y'' + 2y' + 3y = 10 cos x$: $s = 0$",
           r"  $2A + 2B = 10$,  $2B − 2A = 0$",
           r"  $y_p = \frac{5}{2} cos x + \frac{5}{2} sin x$"])

N("vop", "Variation of parameters", "Ex 2",
  formula=[r"$y'' + P y' + Q y = G$",
           r"$W = y_1 y_2' − y_1' y_2$",
           r"$u_1' = −\frac{y_2 G}{W}$,  $u_2' = \frac{y_1 G}{W}$",
           r"$y_p = u_1 y_1 + u_2 y_2$"],
  body=r"Use it when $G$ isn't a trial-solution family, like $sec x$ or $\frac{e^x}{x}$. Normalize so $y''$ has coefficient 1 first.",
  choices=[("Retest R7", "r7")])

N("red", "Reduction of order", "Ex 1",
  formula=[r"$x$ missing: $p = y'$,  $y'' = p \frac{dp}{dy}$",
           r"$y$ missing: $p = y'$,  $y'' = p'$"],
  steps=[r"Check which variable is absent.",
         r"Substitute and solve the first-order equation for $p$.",
         r"Divide by $p$ only after noting $p = 0$ (constant $y$).",
         r"Solve $y' = p$ for $y$."],
  warn="High priority: combines substitution, integrating factor and back-substitution.",
  choices=[("Exam 1 Q2", "e1q2"), ("Retest R2", "r2")])

N("red_known", "Reduction with a known solution", "Ex 2",
  formula=[r"$y'' + P y' + Q y = 0$, one solution $y_1$",
           r"$y_2 = y_1 ∫ \frac{e^{−∫ P dx}}{y_1^2} dx$"],
  warn="Different from the p = y′ substitution for equations missing x or y.")

N("wron", "Wronskian & Abel", "Ex 2",
  formula=[r"$W(y_1, y_2) = y_1 y_2' − y_1' y_2$",
           r"$W = det \mat{y_1, y_2, y_3; y_1', y_2', y_3'; y_1'', y_2'', y_3''}$",
           r"Abel: $W = C e^{−∫ P dx}$",
           r"$W(e^{2x}, e^{3x}) = e^{5x} ≠ 0$ → independent"],
  body="Nonzero at one point means independent. For solutions of the same linear equation, zero at one point means dependent.")

# ================================================================ QUALITATIVE (Exam 2)
N("m_qual", "Qualitative & numerical", "Ex 2",
  choices=[("Autonomous & stability", "auto"), ("Euler's method", "euler"), ("Phase portraits", "phase")])

N("auto", "Autonomous & stability", "Ex 2",
  steps=[r"Solve $f(x) = 0$ for the equilibria.",
         r"Mark them on a line; test the sign of $f$ between them.",
         r"Arrows toward from both sides: stable. Away from both: unstable. Mixed: semistable."],
  formula=[r"Odd multiplicity: sign changes",
           r"Even multiplicity: sign stays the same"],
  choices=[("Exam 2 Q1", "e2q1")])

N("euler", "Euler's method", "Ex 2",
  formula=[r"$y_{n+1} = y_n + h f(x_n, y_n)$",
           r"$x_{n+1} = x_n + h$"],
  body="Keep fractions exact until the last step.",
  choices=[("Exam 2 Q2", "e2q2")])

N("phase", "Phase portraits", "Ex 3",
  formula=[r"$λ^2 − Tλ + D = 0$,  $Δ = T^2 − 4D$",
           r"$D < 0$: saddle",
           r"$D > 0$, $Δ > 0$: node (stable if $T < 0$)",
           r"$D > 0$, $Δ < 0$: spiral (stable if $T < 0$)",
           r"$T = 0$, $D > 0$: center",
           r"$Δ = 0$: repeated λ: improper node if defective, star if not"],
  body="Zero eigenvalues need more analysis; don't classify them from this table.")

# ================================================================ SYSTEMS (Exam 3)
N("m_sys", "Systems", "Ex 3",
  choices=[
      ("Convert to first order", "conv"),
      ("Elimination", "elim"),
      ("Real eigenvalues", "real"),
      ("Complex eigenvalues", "cplx"),
      ("Defective repeated eigenvalues", "defect"),
      ("Homework 5.6", "hw"),
  ])

N("conv", "Convert to first order", "Ex 3",
  formula=[r"$x_1 = y$, $x_2 = y'$, $x_3 = y''$",
           r"$x_1' = x_2$, $x_2' = x_3$, $x_3' = $ (from the equation)",
           r"Number of equations = sum of the orders"],
  choices=[("Exam 3 Q1", "e3q1")])

N("elim", "Elimination", "Ex 3",
  steps=[r"Isolate one variable, e.g. $y = \frac{x' − ax − f}{b}$.",
         r"Differentiate the equation for $x'$.",
         r"Substitute the other equation and the expression for $y$.",
         r"Solve the scalar equation for $x$.",
         r"Recover $y$ term by term, with the same constants."],
  warn="Recovering y is where signs and distribution go wrong. Check y in the second equation.",
  choices=[("Examples", "elim_ex")])
N("elim_ex", "Examples", "Ex 3",
  formula=[r"$x' = x + 2y$, $y' = 2x + y$",
           r"  $x'' − 2x' − 3x = 0$",
           r"  $x = C_1 e^{3t} + C_2 e^{−t}$,  $y = C_1 e^{3t} − C_2 e^{−t}$",
           r"$x' = 2x + y + 3t − 4$, $y' = x + 2y$",
           r"  $x'' − 4x' + 3x = −6t + 11$",
           r"  $x = C_1 e^{3t} + C_2 e^t − 2t + 1$",
           r"  $y = C_1 e^{3t} − C_2 e^t + t$"])

N("real", "Real eigenvalues", "Ex 3",
  formula=[r"$det(A − λI) = 0$",
           r"$(A − λI)\bf{v} = \bf{0}$, $\bf{v} ≠ \bf{0}$",
           r"$\bf{X} = Σ C_i e^{λ_i t} \bf{v}_i$",
           r"Check: $Σ λ = \text{tr} A$,  $Π λ = det A$"],
  steps=[r"Triangular: eigenvalues are the diagonal.",
         r"Row-reduce, set a free variable to 1, verify $A\bf{v} = λ\bf{v}$."],
  choices=[("Examples", "real_ex")])
N("real_ex", "Examples", "Ex 3",
  formula=[r"$A = \mat{4, 2; 1, 3}$: $λ = 5, 2$",
           r"  $\bf{X} = C_1 e^{5t}\mat{2; 1} + C_2 e^{2t}\mat{1; −1}$",
           r"$A = \mat{1, 1, 0; 0, 2, 1; 0, 0, 3}$: $λ = 1, 2, 3$",
           r"  $\mat{1; 0; 0}$, $\mat{1; 1; 0}$, $\mat{1; 2; 2}$"])

N("cplx", "Complex eigenvalues", "Ex 3",
  formula=[r"$λ = a + bi$,  $\bf{v} = \bf{p} + i\bf{q}$",
           r"$\bf{X}_1 = e^{at}(\bf{p} cos bt − \bf{q} sin bt)$",
           r"$\bf{X}_2 = e^{at}(\bf{p} sin bt + \bf{q} cos bt)$"],
  steps=[r"Factor $det(A − λI)$ carefully; check signs with trace and determinant.",
         r"Use $λ = a + bi$ in one row of $A − λI$ to get $\bf{v}$.",
         r"Split $\bf{v}$ into real vectors $\bf{p}$ and $\bf{q}$.",
         r"Build $\bf{X}_1$, $\bf{X}_2$; add the real-eigenvalue solution for 3×3."],
  warn="Exam 3 Q3 scored about 3/15: determinant signs, pairing, real solutions. Retest it.",
  choices=[("Exam 3 Q3", "e3q3"), ("Retest R3", "r3")])

N("defect", "Defective repeated eigenvalues", "Ex 3",
  formula=[r"$(A − λI)\bf{v}_1 = \bf{0}$",
           r"$(A − λI)\bf{v}_2 = \bf{v}_1$",
           r"$\bf{X} = C_1 e^{λt}\bf{v}_1 + C_2 e^{λt}(t\bf{v}_1 + \bf{v}_2)$"],
  body="Only defective if there's one independent eigenvector. Two eigenvectors: no generalized vector needed.",
  warn="Don't forget t·v₁ in the second solution.",
  choices=[("Exam 3 Q2", "e3q2")])

N("hw", "Homework 5.6", "Ex 3",
  formula=[r"#1 $A = \mat{−2, 1; −1, −4}$, $λ = −3$",
           r"  $\mat{1; −1}$, $\mat{1; 0}$; stable improper node",
           r"  $\bf{X} = C_1 e^{−3t}\mat{1; −1} + C_2 e^{−3t}\mat{t + 1; −t}$",
           r"#2 $A = \mat{3, −1; 1, 1}$, $λ = 2$",
           r"  $\bf{X} = C_1 e^{2t}\mat{1; 1} + C_2 e^{2t}\mat{t + 1; t}$; unstable",
           r"#3 $A = \mat{1, −2; 2, 5}$, $λ = 3$",
           r"  $\bf{X} = C_1 e^{3t}\mat{1; −1} + C_2 e^{3t}\mat{t; −t − \frac{1}{2}}$; unstable"])

# ================================================================ APPLICATIONS
N("m_apps", "Applications", "Apps",
  body="Standard topics; not confirmed for this final.",
  formula=[r"Growth/decay: $y' = ky$ → $y = y_0 e^{kt}$",
           r"Logistic: $P' = rP(1 − \frac{P}{K})$",
           r"  $P = \frac{K}{1 + \frac{K − P_0}{P_0} e^{−rt}}$",
           r"Cooling: $T' = −k(T − T_a)$",
           r"  $T = T_a + (T_0 − T_a) e^{−kt}$",
           r"Mixing: $A' = $ (rate in) − $\frac{A}{V}$ (flow out)",
           r"Spring: $m x'' + c x' + k x = F(t)$",
           r"  $c^2 − 4mk$: $> 0$ over, $= 0$ critical, $< 0$ under",
           r"  $ω_n = \sqrt{\frac{k}{m}}$",
           r"RLC: $L q'' + R q' + \frac{q}{C} = E(t)$"])

# ================================================================ PREVIOUS EXAMS
N("exams", "Previous exam problems", "Final",
  body="Reconstructed from earlier reviews. Work each before tapping.",
  choices=[
      ("Exam 1 Q1  Piecewise", "e1q1"), ("Exam 1 Q2  y y″ + 3(y′)² = 4y y′", "e1q2"),
      ("Exam 1 Q3  Homogeneous", "e1q3"), ("Exam 1 Q4  Bernoulli", "e1q4"),
      ("Exam 2 Q1  Stability", "e2q1"), ("Exam 2 Q2  Euler", "e2q2"),
      ("Exam 2 Q3  Reverse characteristic", "e2q3"), ("Exam 2 Q4  Third-order", "e2q4"),
      ("Exam 3 Q1  Conversion", "e3q1"), ("Exam 3 Q2  Defective", "e3q2"),
      ("Exam 3 Q3  Complex 3×3", "e3q3"), ("Exam 3 Q4  Duplication", "e3q4"),
  ])

problem("e1q1", "Exam 1 Q1", "Ex 1",
        [r"Show $y = 0$ for $x ≥ c$, $y = −(x − c)^2$ for $x < c$",
         r"solves $y' = 2\sqrt{−y}$ everywhere."],
        [r"$x > c$: $y' = 0 = 2\sqrt{0}$",
         r"$x < c$: $y' = −2(x − c)$; $2\sqrt{(x − c)^2} = 2|x − c| = −2(x − c)$",
         r"$x = c$: right limit $\frac{0 − 0}{h} = 0$",
         r"  left limit $\frac{−h^2 − 0}{h} = −h → 0$",
         r"$y'(c) = 0 = 2\sqrt{−y(c)}$ ✓"])

problem("e1q2", "Exam 1 Q2", "Ex 1",
        [r"Solve $y y'' + 3(y')^2 = 4y y'$"],
        [r"$p = y'$, $y'' = p \frac{dp}{dy}$: $y \frac{dp}{dy} + 3p = 4y$",
         r"$\frac{dp}{dy} + \frac{3}{y} p = 4$, $μ = y^3$",
         r"$y^3 p = y^4 + C$",
         r"$z = y^4$: $z' − 4z = 4C$",
         r"$y^4 = C_1 + C_2 e^{4x}$",
         r"  $y = ±(C_1 + C_2 e^{4x})^{1/4}$; check constant solutions"])

problem("e1q3", "Exam 1 Q3", "Ex 1",
        [r"Solve $(x^2 + xy + 3y^2) dx − (x^2 + 2xy) dy = 0$"],
        [r"$y' = \frac{1 + u + 3u^2}{1 + 2u}$, $u = \frac{y}{x}$",
         r"$x u' = \frac{1 + u^2}{1 + 2u}$",
         r"$∫ \frac{1}{1 + u^2} du + ∫ \frac{2u}{1 + u^2} du = ln |x| + C$",
         r"$arctan \frac{y}{x} + ln(1 + \frac{y^2}{x^2}) = ln |x| + C$"],
        "Leave it implicit. It is not exact: M_y = x + 6y, N_x = −2x − 2y.")

problem("e1q4", "Exam 1 Q4", "Ex 1",
        [r"Solve $y' + 2 tan(x) y = sin(x) y^3$"],
        [r"$n = 3$, $u = y^{−2}$: $u' − 4 tan(x) u = −2 sin x$",
         r"$μ = cos^4 x$",
         r"$u cos^4 x = \frac{2}{5} cos^5 x + C$",
         r"$y = ±(\frac{2}{5} cos x + C sec^4 x)^{−1/2}$, and $y = 0$"])

problem("e2q1", "Exam 2 Q1", "Ex 2",
        [r"Classify the equilibria of",
         r"$x' = −E(x) x (x − 1)^2 (x − 2)(x − 4)^2$, $E > 0$"],
        [r"Signs: $x < 0$: −,  $0$–$1$: +,  $1$–$2$: +,  $2$–$4$: −,  $x > 4$: −",
         r"$x = 0$: unstable",
         r"$x = 1$: semistable (attracts from left)",
         r"$x = 2$: asymptotically stable",
         r"$x = 4$: semistable (attracts from right)"])

problem("e2q2", "Exam 2 Q2", "Ex 2",
        [r"$y' = 2(x + y)$, $y(0) = 2$, $h = \frac{1}{4}$", r"Approximate $y(\frac{3}{4})$."],
        [r"$y_1 = 2 + \frac{1}{4} · 2(0 + 2) = 3$",
         r"$y_2 = 3 + \frac{1}{4} · 2(\frac{1}{4} + 3) = \frac{37}{8}$",
         r"$y_3 = \frac{37}{8} + \frac{1}{4} · 2(\frac{1}{2} + \frac{37}{8}) = \frac{115}{16}$",
         r"$y(\frac{3}{4}) ≈ 7.1875$"])

problem("e2q3", "Exam 2 Q3", "Ex 2",
        [r"Minimum-order constant-coefficient ODE for",
         r"$y = (1 + x^2) sin 2x + 1$"],
        [r"$±2i$, each multiplicity 3 (because of $x^2$); $r = 0$ for the 1",
         r"$r(r^2 + 4)^3 = r^7 + 12r^5 + 48r^3 + 64r$",
         r"$y^{(7)} + 12y^{(5)} + 48y''' + 64y' = 0$"])

problem("e2q4", "Exam 2 Q4", "Ex 2",
        [r"Solve $y''' − 5y'' + 9y' − 5y = 0$"],
        [r"$(r − 1)(r^2 − 4r + 5) = 0$",
         r"$r = 1$, $r = 2 ± i$",
         r"$y = C_1 e^x + e^{2x}(C_2 cos x + C_3 sin x)$"])

problem("e3q1", "Exam 3 Q1", "Ex 3",
        [r"Convert to a first-order system:", r"$x'' + 2x' = t + y'$", r"$y'' + 3y = x$"],
        [r"$x_1 = x$, $x_2 = x'$, $y_1 = y$, $y_2 = y'$",
         r"$x_1' = x_2$",
         r"$x_2' = −2x_2 + t + y_2$",
         r"$y_1' = y_2$",
         r"$y_2' = x_1 − 3y_1$"])

problem("e3q2", "Exam 3 Q2", "Ex 3",
        [r"Solve $\bf{X}' = A\bf{X}$, $A = \mat{1, −4; 1, 5}$"],
        [r"$(λ − 3)^2 = 0$; one eigenvector, so defective",
         r"$\bf{v}_1 = \mat{−2; 1}$,  $\bf{v}_2 = \mat{1; 0}$",
         r"$\bf{X} = C_1 e^{3t}\mat{−2; 1} + C_2 e^{3t}\mat{1 − 2t; t}$"])

problem("e3q3", "Exam 3 Q3", "Ex 3",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{1, 0, −2; 0, 3, 0; 2, 0, 1}$"],
        [r"$det(A − λI)$",
         r"  $= (3 − λ)[(1 − λ)^2 + 4]$",
         r"$λ = 3$,  $λ = 1 ± 2i$",
         r"$λ = 3$: $\mat{0; 1; 0}$",
         r"$λ = 1 + 2i$: $\bf{v} = \mat{1; 0; −i}$, $\bf{p} = \mat{1; 0; 0}$, $\bf{q} = \mat{0; 0; −1}$",
         r"$\bf{X} = C_1 e^{3t}\mat{0; 1; 0} + C_2 e^t\mat{cos 2t; 0; sin 2t} + C_3 e^t\mat{sin 2t; 0; −cos 2t}$"])

problem("e3q4", "Exam 3 Q4", "Ex 3",
        [r"Solve $y'' + 4y' = (6x + 2)e^{−2x} − 4y$"],
        [r"$y'' + 4y' + 4y = (6x + 2)e^{−2x}$",
         r"$r = −2$ has multiplicity 2, so $s = 2$",
         r"$y_p = x^2(Ax + B)e^{−2x}$: $6Ax + 2B = 6x + 2$",
         r"$y = e^{−2x}(C_1 + C_2 x + x^2 + x^3)$"])

# ================================================================ RETEST (weak areas)
N("retest", "Retest problems", "Practice",
  body="New problems on the topics flagged for retention checks.",
  choices=[
      ("R1  Homogeneous first-order", "r1"), ("R2  Reduction, x missing", "r2"),
      ("R3  Complex 3×3 system", "r3"), ("R4  Trig undetermined coefficients", "r4"),
      ("R5  Reverse characteristic", "r5"), ("R6  Bernoulli", "r6"),
      ("R7  Variation of parameters", "r7"),
  ])

problem("r1", "R1", "Practice",
        [r"Solve $(x^2 + 3y^2) dx − 2xy dy = 0$"],
        [r"$y' = \frac{1 + 3u^2}{2u}$, so $x u' = \frac{1 + u^2}{2u}$",
         r"$∫ \frac{2u}{1 + u^2} du = ∫ \frac{dx}{x}$",
         r"$ln(1 + u^2) = ln |x| + C$",
         r"$y^2 = C x^3 − x^2$"])

problem("r2", "R2", "Practice",
        [r"Solve $y y'' + (y')^2 = 0$"],
        [r"$p = y'$: $y p \frac{dp}{dy} + p^2 = 0$, so $\frac{dp}{dy} = −\frac{p}{y}$",
         r"$p = \frac{C}{y}$: $y y' = C$",
         r"$y^2 = C_1 x + C_2$"])

problem("r3", "R3", "Practice",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{2, 0, 0; 0, 0, 1; 0, −4, 0}$"],
        [r"$λ = 2$, $±2i$",
         r"$λ = 2i$: $\bf{v} = \mat{0; 1; 2i}$, $\bf{p} = \mat{0; 1; 0}$, $\bf{q} = \mat{0; 0; 2}$",
         r"$\bf{X} = C_1 e^{2t}\mat{1; 0; 0} + C_2\mat{0; cos 2t; −2 sin 2t} + C_3\mat{0; sin 2t; 2 cos 2t}$"],
        "The complex pair is a center: no exponential factor.")

problem("r4", "R4", "Practice",
        [r"Solve $y'' − y' − 2y = 10 sin x$"],
        [r"$r = 2, −1$; $i$ is not a root, $s = 0$",
         r"$y_p = A cos x + B sin x$: $−3A − B = 0$, $A − 3B = 10$",
         r"$A = 1$, $B = −3$",
         r"$y = C_1 e^{2x} + C_2 e^{−x} + cos x − 3 sin x$"])

problem("r5", "R5", "Practice",
        [r"Minimum-order ODE for $y = x e^{−x} + 5$"],
        [r"$x e^{−x}$: $r = −1$ twice; $5$: $r = 0$",
         r"$r(r + 1)^2 = r^3 + 2r^2 + r$",
         r"$y''' + 2y'' + y' = 0$"])

problem("r6", "R6", "Practice",
        [r"Solve $y' + y = e^x y^2$"],
        [r"$n = 2$, $u = y^{−1}$: $u' − u = −e^x$",
         r"$(e^{−x} u)' = −1$, $u = (C − x) e^x$",
         r"$y = \frac{e^{−x}}{C − x}$, and $y = 0$"])

problem("r7", "R7", "Practice",
        [r"Solve $y'' + y = sec x$"],
        [r"$y_1 = cos x$, $y_2 = sin x$, $W = 1$",
         r"$u_1' = −tan x$ → $u_1 = ln |cos x|$",
         r"$u_2' = 1$ → $u_2 = x$",
         r"$y = C_1 cos x + C_2 sin x + cos x ln |cos x| + x sin x$"])

# ================================================================ MIXED FINAL (Phase 5: no method names)
N("final", "Mixed final practice", "Final",
  body="No method names. Identify, solve, then check. Self-graded; not the professor's rubric.",
  choices=[(f"Problem {i}", f"f{i}") for i in range(1, 11)])

FINAL = [
    ("r6", [r"Solve $y' + y = e^x y^2$"]),
    ("e1q3", [r"Solve $(x^2 + xy + 3y^2) dx − (x^2 + 2xy) dy = 0$"]),
    ("r2", [r"Solve $y y'' + (y')^2 = 0$"]),
    ("exact_ex", [r"Solve $(2xy + e^x) dx + (x^2 + 3y^2 − 4) dy = 0$"]),
    ("e2q4", [r"Solve $y''' − 5y'' + 9y' − 5y = 0$"]),
    ("r5", [r"Find a minimum-order ODE for $y = x e^{−x} + 5$"]),
    ("r4", [r"Solve $y'' − y' − 2y = 10 sin x$"]),
    ("e3q4", [r"Solve $y'' + 4y' = (6x + 2)e^{−2x} − 4y$"]),
    ("e3q3", [r"Solve $\bf{X}' = A\bf{X}$, $A = \mat{1, 0, −2; 0, 3, 0; 2, 0, 1}$"]),
    ("hw3", [r"Solve $\bf{X}' = A\bf{X}$, $A = \mat{1, −2; 2, 5}$"]),
]
for i, (src, eq) in enumerate(FINAL, 1):
    target = f"{src}_ans" if src not in ("exact_ex", "hw3") else ("exact_ex" if src == "exact_ex" else "hw")
    N(f"f{i}", f"Problem {i}", "Final", formula=eq, choices=[("Show answer", target)])

# ================================================================ MISTAKES
MISTAKES = [
    ("Determinant signs", "Expand slowly; check Σλ = trace and Πλ = det."),
    ("Integrating-factor signs", "μ = e^(∫P dx) uses P with its sign, after standard form."),
    ("Not dividing every term by μ", "Divide the C term too: y = (∫μQ dx + C)/μ."),
    ("Exponent manipulation", "y^(−3) = F means y = F^(−1/3). Write each step."),
    ("Missing ± branches", "Even roots of y need ±: y² = F gives y = ±√F."),
    ("Missing zero or constant solutions", "Before dividing by y, p or g(y), note the solutions that makes zero."),
    ("Copying the equation wrong", "Re-read the original after copying; compare term by term."),
    ("Treating nonlinear as linear", "A y^n, y·y′ or (y′)² term means it's not linear."),
    ("Skipping the exactness check", "Compute M_y and N_x before integrating."),
    ("ln vs arctan integrals", "∫2u/(1+u²) = ln(1+u²); ∫1/(1+u²) = arctan u."),
    ("Negative discriminants", "b² − 4ac < 0 means complex roots, a ± bi."),
    ("Constant term in reverse problems", "A constant in the solution needs r = 0."),
    ("Distribution when recovering a variable", "Substitute every term with brackets; check in the second equation."),
    ("Zero eigenvector", "Set the free variable to 1. Zero means λ is wrong."),
    ("Missing t·v₁", "Defective: X₂ = e^(λt)(t v₁ + v₂)."),
    ("Unjustified duplication", "Write: r has multiplicity s, so multiply by x^s."),
    ("Missing C", "Add the constant the moment you integrate."),
]
N("mistakes", "My mistakes", "Mistakes",
  choices=[(name, f"mk{i}") for i, (name, _) in enumerate(MISTAKES, 1)])
for i, (name, fix) in enumerate(MISTAKES, 1):
    N(f"mk{i}", name, "Mistakes", body=fix)

# ================================================================ CHECKLIST
N("checklist", "Exam-day checklist", "Final",
  choices=[("Before solving", "ck1"), ("While solving", "ck2"), ("Before submitting", "ck3")])
N("ck1", "Before solving", "Final",
  steps=["Copy the equation correctly.", "Identify the equation type.",
         "Choose the method.", "Normalize if the method needs it."])
N("ck2", "While solving", "Final",
  steps=["Keep every sign.", "Write substitutions out.", "Include the integrating factor.",
         "Check each division for lost solutions.", "Add arbitrary constants.",
         "Verify characteristic roots.", "Check duplication before choosing the particular trial."])
N("ck3", "Before submitting", "Final",
  steps=["Check the answer in the original equation.", "Include every independent solution.",
         "Include ± branches and zero solutions.", "Apply initial conditions.",
         "Verify eigenvectors and generalized eigenvectors.",
         "Decide whether an implicit answer is fine.",
         "Number of constants = order of the equation."])

# ================================================================ FORMULAS
N("formulas", "Formulas", "Formulas",
  choices=[("Integrals", "fm_int"), ("Algebra & complex", "fm_alg"),
           ("Trig identities", "fm_trig"), ("Determinants & eigenvectors", "fm_det")])
N("fm_int", "Integrals", "Formulas",
  formula=[r"$∫ x^n dx = \frac{x^{n+1}}{n + 1}$  ($n≠−1$)",
           r"$∫ \frac{dx}{x} = ln |x|$",
           r"$∫ e^{ax} dx = \frac{e^{ax}}{a}$",
           r"$∫ tan x dx = −ln |cos x|$,  $∫ cot x dx = ln |sin x|$",
           r"$∫ \frac{du}{a^2 + u^2} = \frac{1}{a} arctan \frac{u}{a}$",
           r"$∫ \frac{du}{\sqrt{a^2 − u^2}} = arcsin \frac{u}{a}$",
           r"$∫ \frac{f'}{f} dx = ln |f|$,  $∫ \frac{2u}{1 + u^2} du = ln(1 + u^2)$",
           r"$\frac{1}{(u − a)(u − b)} = \frac{1}{a − b}(\frac{1}{u − a} − \frac{1}{u − b})$",
           r"$∫ u dv = uv − ∫ v du$"],
  warn="Never pull a variable factor outside an integral.")
N("fm_alg", "Algebra & complex", "Formulas",
  formula=[r"$r = \frac{−b ± \sqrt{b^2 − 4ac}}{2a}$,  $\sqrt{−a} = i\sqrt{a}$",
           r"$i^2 = −1$, $i^3 = −i$, $i^4 = 1$",
           r"$e^{iθ} = cos θ + i sin θ$",
           r"$e^{k ln |x|} = |x|^k$",
           r"$y^{−2} = F$ → $y = ±F^{−1/2}$ ($F > 0$)",
           r"$y^{−3} = F$ → $y = F^{−1/3}$"])
N("fm_trig", "Trig identities", "Formulas",
  formula=[r"$sin^2 x + cos^2 x = 1$,  $1 + tan^2 x = sec^2 x$",
           r"$arctan 1 = \frac{π}{4}$,  $arctan \sqrt{3} = \frac{π}{3}$,  $arctan \frac{1}{\sqrt{3}} = \frac{π}{6}$"])
N("fm_det", "Determinants & eigenvectors", "Formulas",
  formula=[r"$det \mat{a, b; c, d} = ad − bc$",
           r"$det(A − λI) = λ^2 − (a + d)λ + (ad − bc)$",
           r"3×3: $a(ei − fh) − b(di − fg) + c(dh − eg)$",
           r"Check $A\bf{v} = λ\bf{v}$ and $(A − λI)\bf{v}_2 = \bf{v}_1$",
           r"$Σ λ = \text{tr} A$,  $Π λ = det A$"])

# ================================================================ PLAN & STATUS
N("plan", "Plan & status", "Plan",
  choices=[("Study phases", "phases"), ("Where you stand", "status"), ("About this final", "context")])
N("phases", "Study phases", "Plan",
  steps=["Identify the method (drill), no solving.",
         "Exam 1 problems: homogeneous, reduction, Bernoulli, exact, piecewise.",
         "Complex roots: scalar, eigenvalues, eigenvectors, real solutions.",
         "Nonhomogeneous: polynomial, exponential, trig, single and double duplication.",
         "Mixed final practice, no method names.",
         "For each miss: find the first wrong step, then retest a new problem."])
N("status", "Where you stand", "Plan",
  body=["Exams: 1 at 42%, 2 at about 76%, 3 at 68%. Exam 1 is the biggest opportunity.",
        "Stronger: Euler, stability, conversion, real and defective systems, polynomial/exponential UC, separable, Bernoulli, exact.",
        "Retention checks: complex eigenvalues and real solutions, homogeneous first-order, rational integrals, reduction (x missing), trig UC, nonhomogeneous elimination, piecewise, reverse characteristic."])
N("context", "About this final", "Plan",
  body=["Cumulative across Exams 1–3; the topic split is unknown.",
        "Laplace transforms reportedly weren't covered; don't prioritize them unless confirmed.",
        "Previous problems are reconstructed and haven't been rechecked against the original exams."])

# ================================================================ icons
T.icons({
    "drill": "questionmark.circle", "m_first": "1.circle", "m_higher": "2.circle", "m_qual": "chart.xyaxis.line",
    "m_sys": "square.grid.3x3", "m_apps": "gearshape.2", "exams": "doc.text.magnifyingglass",
    "retest": "arrow.clockwise", "final": "timer", "mistakes": "exclamationmark.triangle",
    "checklist": "checklist", "formulas": "function", "plan": "map",
    "sep": "divide", "lin": "line.diagonal", "bern": "textformat.superscript", "exact": "equal.square",
    "nonexact": "multiply.square", "homog": "arrow.left.arrow.right", "piece": "chart.line.flattrend.xyaxis",
    "exist": "checkmark.shield", "char": "x.squareroot", "rev": "arrow.uturn.backward", "uc": "list.bullet.rectangle",
    "vop": "slider.horizontal.3", "red": "arrow.down.right", "red_known": "arrow.down.forward",
    "wron": "square.grid.3x3", "auto": "arrow.up.and.down", "euler": "stairs", "phase": "tornado",
    "conv": "square.stack.3d.up", "elim": "arrow.triangle.merge", "real": "arrow.up.right",
    "cplx": "arrow.triangle.2.circlepath", "defect": "repeat", "hw": "book",
    "fm_int": "sum", "fm_alg": "number", "fm_trig": "waveform.path", "fm_det": "square.grid.2x2",
})

if __name__ == "__main__":
    T.main(os.path.join(os.path.dirname(__file__), "..", "FinalTutor", "tutor.json"))

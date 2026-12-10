#!/usr/bin/env python3
r"""Builds DiffEqTutor/tutor.json, the menu tree for the MATH 2650 Exam 3 watch app.

Node format and math markup: see tools/treelib.py.
Every answer here is checked by tools/verify_diffeq.py (SymPy).

Run:  python3 tools/build_diffeq_tree.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from treelib import Tree  # noqa: E402

T = Tree()
N = T.N

# ================================================================ HOME
N("root", "Problem type", "2650",
  choices=[
      ("Complementary solutions", "a_comp"),
      ("Undetermined coefficients", "b_uc"),
      ("First-order system conversion", "c_conv"),
      ("Elimination", "d_elim"),
      ("Distinct real eigenvalues", "e_real"),
      ("Complex eigenvalues", "f_cplx"),
      ("Repeated & defective eigenvalues", "g_rep"),
      ("My mistakes", "mistakes"),
      ("Study plan & practice", "plan"),
      ("Simulated exam", "exam"),
      ("Official review Q1–10", "review"),
      ("Tricks & prerequisites", "tricks"),
  ])

# ================================================================ A
N("a_comp", "Complementary solutions", "Mod A",
  formula=[
      r"$ay'' + by' + cy = 0$ → $ar^2 + br + c = 0$",
      r"Distinct real $r_1, r_2$: $y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$",
      r"Repeated $r$: $y = (C_1 + C_2 x) e^{rx}$",
      r"Multiplicity $m$: $e^{rx}$ times a degree $m − 1$ polynomial",
      r"Complex $α ± βi$:",
      r"  $y = e^{αx}(C_1 cos βx + C_2 sin βx)$",
  ],
  steps=[
      r"Write the characteristic polynomial: $y^{(n)} → r^n$.",
      r"Factor it. Try grouping or synthetic division for cubics.",
      r"Write one independent solution per root, counting multiplicity.",
  ],
  warn="An nth-order equation needs n independent solutions and n constants.")

# ================================================================ B
N("b_uc", "Undetermined coefficients", "Mod B",
  formula=[
      r"$y = y_c + y_p$",
      r"$f(x) = P_m(x) e^{rx} cos kx$ or $sin kx$ → triple $(m, r, k)$",
      r"Test root: $r + ki$",
      r"$s$ = how many times $r + ki$ is a characteristic root",
      r"$y_p = x^s e^{rx} [A_m(x) cos kx + B_m(x) sin kx]$",
  ],
  steps=[
      r"Solve the homogeneous equation for $y_c$.",
      r"Read off $(m, r, k)$ from the forcing.",
      r"Find $s$: compare $r + ki$ with the characteristic roots.",
      r"Write the full trial with every coefficient, times $x^s$.",
      r"Differentiate, substitute, match coefficients of each term.",
      r"Answer $y = y_c + y_p$.",
  ],
  warn="x^s multiplies the whole trial, every term. Copy each coefficient when matching.",
  choices=[
      ("Trial-solution table", "b_table"),
      ("Duplication and resonance", "b_dup"),
      ("Matching coefficients cleanly", "b_match"),
      ("Example: combined forcing", "b_ex1"),
  ])

N("b_table", "Trial-solution table", "Mod B",
  formula=[
      r"Constant → $A$",
      r"$ax + b$ → $Ax + B$",
      r"$ax^2 + bx + c$ → $Ax^2 + Bx + C$",
      r"$e^{rx}$ → $A e^{rx}$",
      r"$cos kx$ or $sin kx$ → $A cos kx + B sin kx$",
      r"$P_m(x) e^{rx}$ → $(A_m x^m + ⋯ + A_0) e^{rx}$",
      r"$P_m(x) e^{rx} cos kx$ →",
      r"  $e^{rx}[A_m(x) cos kx + B_m(x) sin kx]$",
  ],
  body=r"A cosine alone still needs both $cos$ and $sin$ in the trial.")

N("b_dup", "Duplication and resonance", "Mod B",
  formula=[
      r"$s = 0$: $r + ki$ is not a root",
      r"$s = 1$: a simple root, so multiply by $x$",
      r"$s = 2$: a double root, so multiply by $x^2$",
      r"$y'' + 4y = 4 cos 2x$: $2i$ is a root, $s = 1$",
      r"  $y_p = x(A cos 2x + B sin 2x)$",
      r"$y'' + 4y' + 4y = (6x + 2)e^{−2x}$: $−2$ is a double root",
      r"  $y_p = x^2 (Ax + B) e^{−2x}$",
  ],
  body=r"After multiplying, check that no term of $y_p$ is still a solution of the homogeneous equation.",
  warn="Resonance with cos kx means the root is ki, not k.")

N("b_match", "Matching coefficients cleanly", "Mod B",
  steps=[
      r"Write $y_p$, $y_p'$, $y_p''$ on separate lines before substituting.",
      r"Multiply each by its coefficient from the equation, with its sign.",
      r"When subtracting a bracket, change the sign of every term inside.",
      r"Group by $x^2 e^{rx}$, $x e^{rx}$, $e^{rx}$ (or by $cos$ and $sin$).",
      r"Write one equation per group. The number of equations equals the number of unknowns.",
  ],
  warn="Recurring: dropped coefficients and lost negatives. Re-read each line before grouping.")

N("b_ex1", "Example: combined forcing", "Mod B",
  formula=[
      r"$y'' − 3y' + 2y = (2x + 5)e^{3x}$",
      r"$r = 1, 2$; triple $(1, 3, 0)$; $3$ is not a root, $s = 0$",
      r"$y_p = (Ax + B)e^{3x}$",
      r"$2A = 2$,  $3A + 2B = 5$ → $A = 1$, $B = 1$",
      r"$y = C_1 e^x + C_2 e^{2x} + (x + 1)e^{3x}$",
  ])

# ================================================================ C
N("c_conv", "First-order system conversion", "Mod C",
  formula=[
      r"$x_1 = u$,  $x_2 = u'$,  …,  $x_n = u^{(n−1)}$",
      r"$x_1' = x_2$,  $x_2' = x_3$,  …",
      r"$x_n' = $ (solve the equation for $u^{(n)}$)",
      r"$u^2 → x_1^2$,  $t u' → t x_2$",
      r"Coupled system: number of states = sum of the orders",
  ],
  steps=[
      r"Define one state per derivative below the highest order.",
      r"Chain them: each state's derivative is the next state.",
      r"Isolate the highest derivative and rewrite it in states.",
  ],
  warn="Nonlinear terms like u² don't need a new state. Keep t as t.",
  choices=[("Example: review Q4", "c_ex")])

N("c_ex", "Example: review Q4", "Mod C",
  formula=[
      r"A: $u''' + 2u'' − tu' + u^2 = sin t$",
      r"  $x_1' = x_2$,  $x_2' = x_3$",
      r"  $x_3' = −2x_3 + t x_2 − x_1^2 + sin t$",
      r"B: $x'' + 2x' − y' = t$,  $y'' − x + 3y = 0$",
      r"  $x_1 = x$, $x_2 = x'$, $x_3 = y$, $x_4 = y'$",
      r"  $x_1' = x_2$,  $x_2' = −2x_2 + x_4 + t$",
      r"  $x_3' = x_4$,  $x_4' = x_1 − 3x_3$",
  ])

# ================================================================ D
N("d_elim", "Elimination", "Mod D",
  formula=[
      r"$x' = ax + by + f(t)$",
      r"$y' = cx + dy + g(t)$",
      r"Operator form: $(D − a)x − by = f$,  $−cx + (D − d)y = g$",
      r"$y = \frac{x' − ax − f}{b}$",
  ],
  steps=[
      r"Isolate $y$ from the first equation.",
      r"Differentiate that expression for $y'$.",
      r"Substitute both into the second equation: a second-order equation in $x$.",
      r"Solve it: $x = x_c + x_p$.",
      r"Recover $y$ from step 1 with the same constants.",
  ],
  warn="Recurring: dropped terms when recovering y. Substitute every term of x and x′, then check.",
  choices=[("Example: review Q5", "d_ex5"), ("Example: review Q6", "d_ex6")])

N("d_ex5", "Example: review Q5", "Mod D",
  formula=[
      r"$x' = x + 2y$,  $y' = 2x + y$",
      r"$y = \frac{x' − x}{2}$ → $x'' − 2x' − 3x = 0$",
      r"$x = C_1 e^{3t} + C_2 e^{−t}$",
      r"$y = C_1 e^{3t} − C_2 e^{−t}$",
  ])

N("d_ex6", "Example: review Q6", "Mod D",
  formula=[
      r"$x' = 2x + y + 3t − 4$,  $y' = x + 2y$",
      r"$y = x' − 2x − 3t + 4$",
      r"$x'' − 4x' + 3x = −6t + 11$",
      r"$x_p = −2t + 1$",
      r"$x = C_1 e^{3t} + C_2 e^t − 2t + 1$",
      r"$y = C_1 e^{3t} − C_2 e^t + t$",
  ])

# ================================================================ E
N("e_real", "Distinct real eigenvalues", "Mod E",
  formula=[
      r"$\bf{X}' = A\bf{X}$",
      r"$det(A − λI) = 0$",
      r"$(A − λI)\bf{v} = \bf{0}$,  $\bf{v} ≠ \bf{0}$",
      r"$\bf{X}(t) = C_1 e^{λ_1 t}\bf{v}_1 + C_2 e^{λ_2 t}\bf{v}_2 + ⋯$",
      r"Triangular: eigenvalues are the diagonal",
  ],
  steps=[
      r"Build $A − λI$ and its determinant.",
      r"Solve for each $λ$.",
      r"Row-reduce $A − λI$. Set the free variable to 1.",
      r"Check $A\bf{v} = λ\bf{v}$ before writing the solution.",
  ],
  warn="Never the zero vector: a free variable means set it to 1, not 0. Column j goes with variable j.",
  choices=[("Example: review Q7", "e_ex")])

N("e_ex", "Example: review Q7", "Mod E",
  formula=[
      r"$A = \mat{1, 1, 0; 0, 2, 1; 0, 0, 3}$",
      r"$λ = 1, 2, 3$",
      r"$\bf{v}_1 = \mat{1; 0; 0}$, $\bf{v}_2 = \mat{1; 1; 0}$, $\bf{v}_3 = \mat{1; 2; 2}$",
      r"$\bf{X} = C_1 e^t \bf{v}_1 + C_2 e^{2t} \bf{v}_2 + C_3 e^{3t} \bf{v}_3$",
  ])

# ================================================================ F
N("f_cplx", "Complex eigenvalues", "Mod F",
  formula=[
      r"$λ = p ± qi$; take $p + qi$",
      r"$\bf{v} = \bf{a} + i\bf{b}$ (real vectors $\bf{a}$, $\bf{b}$)",
      r"$\bf{X}_1 = e^{pt}(\bf{a} cos qt − \bf{b} sin qt)$",
      r"$\bf{X}_2 = e^{pt}(\bf{a} sin qt + \bf{b} cos qt)$",
      r"$\bf{X} = C_1 \bf{X}_1 + C_2 \bf{X}_2$",
  ],
  steps=[
      r"Characteristic polynomial; quadratic formula for $p ± qi$.",
      r"Use one row of $A − λI$ with $λ = p + qi$ to find $\bf{v}$.",
      r"Split $\bf{v}$ into real part $\bf{a}$ and imaginary part $\bf{b}$.",
      r"Build $\bf{X}_1$ and $\bf{X}_2$ from the formulas.",
  ],
  warn="a and b are vectors, not numbers. Watch the minus in X₁ and the i·i = −1 when checking v.",
  choices=[("3×3 with a complex pair", "f_mixed"), ("Complex arithmetic", "pre_cplx")])

N("f_mixed", "3×3 with a complex pair", "Mod F",
  formula=[
      r"$A = \mat{3, 0, 0; 0, 1, −2; 0, 2, 1}$",
      r"$λ = 3$ → $\mat{1; 0; 0}$",
      r"$λ = 1 + 2i$ → $\bf{v} = \mat{0; i; 1} = \mat{0; 0; 1} + i\mat{0; 1; 0}$",
      r"$\bf{X}_1 = e^t \mat{0; −sin 2t; cos 2t}$,  $\bf{X}_2 = e^t \mat{0; cos 2t; sin 2t}$",
      r"$\bf{X} = C_1 e^{3t}\mat{1; 0; 0} + C_2 \bf{X}_1 + C_3 \bf{X}_2$",
  ],
  body="Three independent real solutions: one from the real eigenvalue, two from the complex pair.")

# ================================================================ G
N("g_rep", "Repeated & defective eigenvalues", "Mod G",
  formula=[
      r"Algebraic multiplicity: times $λ$ is a root",
      r"Geometric multiplicity: number of independent eigenvectors",
      r"Complete: $\bf{X} = C_1 e^{λt}\bf{v}_1 + C_2 e^{λt}\bf{v}_2$",
      r"Defective: $(A − λI)\bf{v}_1 = \bf{0}$,  $(A − λI)\bf{v}_2 = \bf{v}_1$",
      r"$\bf{X} = C_1 e^{λt}\bf{v}_1 + C_2 e^{λt}(t\bf{v}_1 + \bf{v}_2)$",
  ],
  steps=[
      r"Find the repeated $λ$.",
      r"Rank of $A − λI$: rank 0 → complete; rank 1 (for 2×2) → defective.",
      r"Defective: solve $(A − λI)\bf{v}_2 = \bf{v}_1$ with the same $\bf{v}_1$.",
      r"Write the solution with the $t\bf{v}_1$ term.",
  ],
  warn="Recurring: forgetting t·v₁ in the second solution. It's e^(λt)(t v₁ + v₂).",
  choices=[("Example: review Q9", "g_ex9"), ("Example: review Q10", "g_ex10")])

N("g_ex9", "Example: review Q9", "Mod G",
  formula=[
      r"$A = \mat{3, 1; 0, 3}$,  $λ = 3$ twice",
      r"$\bf{v}_1 = \mat{1; 0}$,  $\bf{v}_2 = \mat{0; 1}$",
      r"$\bf{X} = C_1 e^{3t}\mat{1; 0} + C_2 e^{3t}\mat{t; 1}$",
  ])

N("g_ex10", "Example: review Q10", "Mod G",
  formula=[
      r"$A = \mat{1, −4; 1, 5}$,  $(λ − 3)^2 = 0$",
      r"$A − 3I = \mat{−2, −4; 1, 2}$",
      r"$\bf{v}_1 = \mat{−2; 1}$,  $\bf{v}_2 = \mat{1; 0}$",
      r"$\bf{X} = C_1 e^{3t}\mat{−2; 1} + C_2 e^{3t}\mat{1 − 2t; t}$",
  ],
  body=r"Any $\bf{v}_2$ with $(A − 3I)\bf{v}_2 = \bf{v}_1$ works; the answer is equivalent.")

# ================================================================ MISTAKES
N("mistakes", "My mistakes", "Mistakes",
  choices=[
      ("Losing negative signs", "m_sign"),
      ("Dropping coefficients", "m_coef"),
      ("Subtracting a bracket", "m_dist"),
      ("Columns vs variables", "m_cols"),
      ("Zero vector with a free variable", "m_zero"),
      ("Dropping terms in back-substitution", "m_back"),
      ("Vectors treated as numbers", "m_vec"),
      ("Missing t·v₁ in defective solutions", "m_def"),
  ])

N("m_sign", "Losing negative signs", "Mistakes",
  steps=[
      r"Circle every minus sign in the original problem before starting.",
      r"Carry signs with their terms: write $− 2x$, not $2x$ with a minus elsewhere.",
      r"Check: substitute your answer back, or check $A\bf{v} = λ\bf{v}$.",
  ])
N("m_coef", "Dropping coefficients", "Mistakes",
  steps=[
      r"Multiply $y_p''$, $y_p'$, $y_p$ by their coefficients on separate lines.",
      r"Count terms before and after grouping; the counts should match.",
      r"Check one coefficient equation by plugging your values back in.",
  ])
N("m_dist", "Subtracting a bracket", "Mistakes",
  formula=[r"$a − (b − c + d) = a − b + c − d$"],
  body="Rewrite as adding the negative, then change every sign inside the bracket.")
N("m_cols", "Columns vs variables", "Mistakes",
  formula=[r"$\mat{a, b; c, d}\mat{x; y} = \mat{ax + by; cx + dy}$"],
  body=r"Column 1 multiplies $x$ (first component), column 2 multiplies $y$. Label columns before reading off a vector.")
N("m_zero", "Zero vector with a free variable", "Mistakes",
  body=[
      r"An eigenvector is never $\bf{0}$.",
      r"After row reduction, set the free variable to 1 and solve for the others.",
      r"If you got $\bf{0}$, the determinant step has an error: $λ$ is wrong.",
  ])
N("m_back", "Dropping terms in back-substitution", "Mistakes",
  steps=[
      r"Write $x$ and $x'$ out in full, every term, before substituting.",
      r"Substitute term by term into the expression for $y$.",
      r"Check $y$ in the second original equation.",
  ])
N("m_vec", "Vectors treated as numbers", "Mistakes",
  body=[
      r"$\bf{a}$ and $\bf{b}$ in $\bf{a} + i\bf{b}$ are column vectors.",
      r"$\bf{a} cos qt$ scales each component; write the result as a column.",
      r"The final answer is a vector function: every term needs a vector.",
  ])
N("m_def", "Missing t·v₁ in defective solutions", "Mistakes",
  formula=[r"$\bf{X}_2 = e^{λt}(t\bf{v}_1 + \bf{v}_2)$"],
  body=r"Without $t\bf{v}_1$ it is just another multiple of the first solution and fails $\bf{X}' = A\bf{X}$.")

# ================================================================ STUDY PLAN & PRACTICE
N("plan", "Study plan", "Plan",
  body="Work each on paper with no hints, then tap to check.",
  choices=[
      ("1. Complex eigenvalues, 2×2", "p1"),
      ("2. Mixed real and complex 3×3", "p2"),
      ("3. Nontriangular defective", "p3"),
      ("4. Trig forcing and resonance", "p4"),
      ("5. Repeated duplication retest", "p5"),
      ("6. Nonhomogeneous elimination retest", "p6"),
      ("7. Full simulated exam", "exam"),
      ("Where you stand", "status"),
  ])

N("status", "Where you stand", "Plan",
  body=[
      "Solid: characteristic equations, standard and combined forcing, first-order conversion, 2×2 and 3×3 distinct real, triangular defective.",
      "Understood, execution errors: homogeneous and nonhomogeneous elimination, complex eigenvectors (signs).",
      "Guided only: real solutions from complex eigenvectors.",
      "Retest needed: repeated duplication.",
      "Not yet tested: nontriangular defective, mixed 3×3, trig resonance (trig forcing deferred).",
  ])


def problem(pid, title, tag, formula, answer, ans_body=None, show_label="Show answer"):
    N(pid, title, tag, formula=formula, choices=[(show_label, pid + "_ans")])
    N(pid + "_ans", "Answer", tag, formula=answer, body=ans_body)


problem("p1", "Complex eigenvalues", "Plan",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{1, −5; 1, −3}$", r"Give the real general solution."],
        [r"$λ^2 + 2λ + 2 = 0$",
         r"$λ = −1 ± i$",
         r"$\bf{v} = \mat{2 + i; 1} = \mat{2; 1} + i\mat{1; 0}$",
         r"$\bf{X}_1 = e^{−t}\mat{2 cos t − sin t; cos t}$",
         r"$\bf{X}_2 = e^{−t}\mat{2 sin t + cos t; sin t}$",
         r"$\bf{X} = C_1\bf{X}_1 + C_2\bf{X}_2$"],
        "Any nonzero complex multiple of v gives an equivalent answer.")

problem("p2", "Mixed real and complex 3×3", "Plan",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{2, 0, 0; 0, −1, −3; 0, 3, −1}$",
         r"Give three independent real solutions."],
        [r"$λ = 2$, $−1 ± 3i$",
         r"$λ = 2$: $\mat{1; 0; 0}$",
         r"$λ = −1 + 3i$: $\bf{v} = \mat{0; i; 1}$",
         r"$\bf{X}_1 = e^{−t}\mat{0; −sin 3t; cos 3t}$,  $\bf{X}_2 = e^{−t}\mat{0; cos 3t; sin 3t}$",
         r"$\bf{X} = C_1 e^{2t}\mat{1; 0; 0} + C_2\bf{X}_1 + C_3\bf{X}_2$"])

problem("p3", "Nontriangular defective", "Plan",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{3, −1; 1, 1}$"],
        [r"$(λ − 2)^2 = 0$; $A − 2I = \mat{1, −1; 1, −1}$ has rank 1",
         r"$\bf{v}_1 = \mat{1; 1}$,  $\bf{v}_2 = \mat{1; 0}$",
         r"$\bf{X} = C_1 e^{2t}\mat{1; 1} + C_2 e^{2t}\mat{t + 1; t}$"])

problem("p4", "Trig forcing and resonance", "Plan",
        [r"Find the general solution:", r"$y'' + 9y = 6 sin 3x$"],
        [r"$r = ±3i$; triple $(0, 0, 3)$; $3i$ is a root, $s = 1$",
         r"$y_p = x(A cos 3x + B sin 3x)$",
         r"$A = −1$,  $B = 0$",
         r"$y = C_1 cos 3x + C_2 sin 3x − x cos 3x$"])

problem("p5", "Repeated duplication", "Plan",
        [r"Find the general solution:", r"$y'' − 6y' + 9y = (6x + 4)e^{3x}$"],
        [r"$r = 3$ twice; triple $(1, 3, 0)$; $s = 2$",
         r"$y_p = x^2(Ax + B)e^{3x}$",
         r"$A = 1$,  $B = 2$",
         r"$y = e^{3x}(C_1 + C_2 x + 2x^2 + x^3)$"])

problem("p6", "Nonhomogeneous elimination", "Plan",
        [r"Solve by elimination:", r"$x' = x + 2y − t − 1$", r"$y' = 2x + y − 2t − 1$"],
        [r"$y = \frac{x' − x + t + 1}{2}$",
         r"$x'' − 2x' − 3x = −3t − 2$, so $x_p = t$",
         r"$x = C_1 e^{3t} + C_2 e^{−t} + t$",
         r"$y = C_1 e^{3t} − C_2 e^{−t} + 1$"])

# ================================================================ SIMULATED EXAM
N("exam", "Simulated exam", "Exam",
  body=[
      "Ten problems in the order of the review. Do all ten on paper, timed, before checking any.",
      "Self-check each against the answer. This is practice, not the professor's rubric.",
  ],
  choices=[
      ("1. Combined forcing", "x1"),
      ("2. Trig resonance", "p4"),
      ("3. Repeated duplication", "p5"),
      ("4. First-order conversion", "x4"),
      ("5. Homogeneous elimination", "x5"),
      ("6. Nonhomogeneous elimination", "p6"),
      ("7. Distinct real 3×3", "x7"),
      ("8. Mixed real and complex 3×3", "p2"),
      ("9. Triangular defective", "x9"),
      ("10. Nontriangular defective", "p3"),
  ])

problem("x1", "Combined forcing", "Exam",
        [r"Find the general solution:", r"$y'' − y' − 2y = (6x − 1)e^x$"],
        [r"$r = 2, −1$; $1$ is not a root, $s = 0$",
         r"$y_p = (Ax + B)e^x$:  $−2A = 6$,  $A − 2B = −1$",
         r"$A = −3$,  $B = −1$",
         r"$y = C_1 e^{2x} + C_2 e^{−x} − (3x + 1)e^x$"])

problem("x4", "First-order conversion", "Exam",
        [r"Convert without solving:",
         r"A: $u''' + t u'' − (u')^2 = e^t$",
         r"B: $x'' − 3y' + x = 0$,  $y'' + 2x' − y = sin t$"],
        [r"A: $x_1' = x_2$,  $x_2' = x_3$,  $x_3' = −t x_3 + x_2^2 + e^t$",
         r"B: $x_1 = x$, $x_2 = x'$, $x_3 = y$, $x_4 = y'$",
         r"  $x_1' = x_2$,  $x_2' = 3x_4 − x_1$",
         r"  $x_3' = x_4$,  $x_4' = −2x_2 + x_3 + sin t$"])

problem("x5", "Homogeneous elimination", "Exam",
        [r"Solve by elimination:", r"$x' = 4x − y$", r"$y' = 2x + y$"],
        [r"$y = 4x − x'$ → $x'' − 5x' + 6x = 0$",
         r"$x = C_1 e^{2t} + C_2 e^{3t}$",
         r"$y = 2C_1 e^{2t} + C_2 e^{3t}$"])

problem("x7", "Distinct real 3×3", "Exam",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{2, 0, 0; 1, 3, 0; 0, 1, −1}$"],
        [r"$λ = 2, 3, −1$ (lower triangular)",
         r"$λ = 2$: $\mat{−3; 3; 1}$,  $λ = 3$: $\mat{0; 4; 1}$,  $λ = −1$: $\mat{0; 0; 1}$",
         r"$\bf{X} = C_1 e^{2t}\mat{−3; 3; 1} + C_2 e^{3t}\mat{0; 4; 1} + C_3 e^{−t}\mat{0; 0; 1}$"])

problem("x9", "Triangular defective", "Exam",
        [r"Solve $\bf{X}' = A\bf{X}$:", r"$A = \mat{−2, 0; 1, −2}$"],
        [r"$λ = −2$ twice; $A + 2I = \mat{0, 0; 1, 0}$, rank 1",
         r"$\bf{v}_1 = \mat{0; 1}$,  $\bf{v}_2 = \mat{1; 0}$",
         r"$\bf{X} = C_1 e^{−2t}\mat{0; 1} + C_2 e^{−2t}\mat{1; t}$"])

# ================================================================ OFFICIAL REVIEW
N("review", "Official review", "Review",
  choices=[
      ("Q1  Combined forcing", "b_ex1"),
      ("Q2  Trig resonance", "b_dup"),
      ("Q3  Repeated duplication", "b_dup"),
      ("Q4  First-order conversion", "c_ex"),
      ("Q5  Homogeneous elimination", "d_ex5"),
      ("Q6  Nonhomogeneous elimination", "d_ex6"),
      ("Q7  Distinct real 3×3", "e_ex"),
      ("Q8  Mixed real and complex 3×3", "f_mixed"),
      ("Q9  Triangular defective", "g_ex9"),
      ("Q10  Nontriangular defective", "g_ex10"),
  ])

# ================================================================ TRICKS & PREREQUISITES
N("tricks", "Tricks & prerequisites", "Tricks",
  choices=[
      ("Checking an answer fast", "tr_check"),
      ("2×2 shortcuts", "tr_22"),
      ("Determinants", "pre_det"),
      ("Complex arithmetic", "pre_cplx"),
      ("Factoring cubics", "pre_cubic"),
      ("Derivative rules", "pre_diff"),
  ])

N("tr_check", "Checking an answer fast", "Tricks",
  body=[
      r"Scalar equation: substitute $y_p$ only; $y_c$ cancels by design.",
      r"Eigenvector: compute $A\bf{v}$ and compare with $λ\bf{v}$.",
      r"Generalized: check $(A − λI)\bf{v}_2 = \bf{v}_1$.",
      r"System: check the number of constants equals the order.",
  ])

N("tr_22", "2×2 shortcuts", "Tricks",
  formula=[
      r"$λ^2 − (\text{tr} A)λ + det A = 0$",
      r"$A = \mat{a, b; c, d}$: eigenvector $\mat{b; λ − a}$ (if $b ≠ 0$)",
      r"Complex case: same formula with $λ = p + qi$",
      r"Repeated $λ$ but $A ≠ λI$ → defective",
  ])

N("pre_det", "Determinants", "Prereq",
  formula=[
      r"$det \mat{a, b; c, d} = ad − bc$",
      r"3×3: expand along a row or column with zeros",
      r"Triangular or block-diagonal: multiply the diagonal blocks",
  ])

N("pre_cplx", "Complex arithmetic", "Prereq",
  formula=[
      r"$i^2 = −1$,  $\frac{1}{i} = −i$",
      r"$(a + bi)(c + di) = (ac − bd) + (ad + bc)i$",
      r"$\frac{a + bi}{c + di} = \frac{(a + bi)(c − di)}{c^2 + d^2}$",
      r"$e^{iθ} = cos θ + i sin θ$",
      r"$\sqrt{−n} = i\sqrt{n}$",
  ])

N("pre_cubic", "Factoring cubics", "Prereq",
  body=[
      r"Try rational roots: factors of the constant over factors of the leading coefficient.",
      r"Group: $λ^3 + aλ^2 + bλ + ab = (λ + a)(λ^2 + b)$.",
      r"After one root, divide synthetically to get a quadratic.",
  ])

N("pre_diff", "Derivative rules", "Prereq",
  formula=[
      r"$(x e^{rx})' = (1 + rx)e^{rx}$",
      r"$(x^2 e^{rx})'' = (2 + 4rx + r^2 x^2)e^{rx}$",
      r"$(x cos kx)'' = −2k sin kx − k^2 x cos kx$",
      r"$(x sin kx)'' = 2k cos kx − k^2 x sin kx$",
  ])

# ================================================================ icons
T.icons({
    "a_comp": "function", "b_uc": "list.bullet.rectangle", "c_conv": "square.stack.3d.up",
    "d_elim": "arrow.triangle.merge", "e_real": "arrow.up.right.and.arrow.down.left",
    "f_cplx": "arrow.triangle.2.circlepath", "g_rep": "repeat", "mistakes": "exclamationmark.triangle",
    "plan": "checklist", "exam": "timer", "review": "list.number", "tricks": "lightbulb",
    "b_table": "tablecells", "b_dup": "x.squareroot", "b_match": "equal.square",
    "f_mixed": "cube", "pre_cplx": "number", "pre_det": "square.grid.3x3", "pre_cubic": "function",
    "pre_diff": "chart.line.uptrend.xyaxis", "tr_check": "checkmark.seal", "tr_22": "square.grid.2x2",
    "status": "person.crop.circle.badge.checkmark",
})

if __name__ == "__main__":
    T.main(os.path.join(os.path.dirname(__file__), "..", "DiffEqTutor", "tutor.json"))

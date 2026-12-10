#!/usr/bin/env python3
r"""Builds Calc3FinalTutor/tutor.json: MATH 2630 Calculus III final (Fall 2026), watch app.

Node format and math markup: see tools/treelib.py.
Every answer here is checked by tools/verify_calc3final.py (SymPy).

Run:  python3 tools/build_calc3final_tree.py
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
N("root", "Calc 3 Final", "Final",
  choices=[
      ("Start here: next problem", "a1"),
      ("Gap problems (Phase A)", "gaps"),
      ("Mixed diagnostic (Phase B)", "diag"),
      ("Timed mini-exam (Phase D)", "mini"),
      ("Vectors & geometry", "u1"),
      ("Derivatives & optimization", "u2"),
      ("Multiple integrals", "u3"),
      ("My mistakes", "mistakes"),
      ("Formula sheet", "formulas"),
      ("Plan & status", "plan"),
  ])

# ================================================================ UNIT 1: vectors & geometry
N("u1", "Vectors & geometry", "Ex 1",
  choices=[("Dot & cross products", "v_cross"), ("Lines", "v_line"), ("Planes", "v_plane"),
           ("Line–plane & line–line", "v_inter"), ("Curves: tangent, T, length", "v_curve")])

N("v_cross", "Dot & cross products", "Ex 1",
  formula=[r"$\bf{a} · \bf{b} = a_1 b_1 + a_2 b_2 + a_3 b_3$;  $= 0$ ⟺ orthogonal",
           r"$\bf{a} × \bf{b} = ⟨a_2 b_3 − a_3 b_2, a_3 b_1 − a_1 b_3, a_1 b_2 − a_2 b_1⟩$",
           r"Triangle area $= \frac{1}{2} |\bf{a} × \bf{b}|$"],
  body="Use for: a normal to two directions, areas, orthogonality checks.",
  steps=[r"Write both vectors as rows under $\bf{i}$, $\bf{j}$, $\bf{k}$.",
         r"Middle component gets a minus sign.",
         r"Check: $(\bf{a} × \bf{b}) · \bf{a} = 0$."],
  warn="Cross-product signs were an early error. Always dot the result with both vectors.")

N("v_line", "Lines", "Ex 1",
  formula=[r"$\bf{r}(t) = \bf{r}_0 + t\bf{v}$",
           r"$x = x_0 + at$, $y = y_0 + bt$, $z = z_0 + ct$",
           r"Symmetric: $\frac{x − x_0}{a} = \frac{y − y_0}{b} = \frac{z − z_0}{c}$"],
  body="Parallel to a line: reuse its direction. Perpendicular to a plane: direction = the plane's normal.",
  steps=[r"Find one point $\bf{r}_0$.", r"Find a direction $\bf{v}$ (two points: subtract).",
         r"Write $\bf{r}_0 + t\bf{v}$."])

N("v_plane", "Planes", "Ex 1",
  formula=[r"$A(x − x_0) + B(y − y_0) + C(z − z_0) = 0$",
           r"Normal $\bf{n} = ⟨A, B, C⟩$",
           r"Three points: $\bf{n} = \bf{PQ} × \bf{PR}$"],
  steps=[r"Get two direction vectors in the plane.",
         r"Cross them for $\bf{n}$.",
         r"Plug one point; check the other points satisfy it."],
  warn="Check all three points in your final equation; it catches cross-product slips.",
  choices=[("Practice: plane through 3 points", "v1")])

N("v_inter", "Line–plane & line–line", "Ex 1",
  steps=[r"Line meets plane: substitute $x(t), y(t), z(t)$ into the plane, solve for $t$.",
         r"Two lines: parallel if directions are multiples.",
         r"Otherwise set $\bf{r}_1(t) = \bf{r}_2(s)$; solve two equations, test the third.",
         r"Third fails → skew. Works → they intersect."],
  choices=[("Practice: line meets plane", "v2"), ("Practice: two lines", "v3")])

N("v_curve", "Curves: tangent, T, length", "Ex 1",
  formula=[r"Tangent line: $\bf{L}(s) = \bf{r}(t_0) + s \bf{r}'(t_0)$",
           r"$\bf{T}(t) = \frac{\bf{r}'(t)}{|\bf{r}'(t)|}$",
           r"$L = ∫_a^b |\bf{r}'(t)| dt$",
           r"Surfaces meeting: use $x = 2 cos t$, $y = 2 sin t$ for a circle"],
  body="Arc length: simplify the speed first; it's often a perfect square.",
  choices=[("Practice: arc length", "v4"), ("Practice: tangent line", "v6"),
           ("Practice: unit tangent", "v7"), ("Practice: curve of intersection", "v5")])

# ================================================================ UNIT 2: derivatives & optimization
N("u2", "Derivatives & optimization", "Ex 2",
  choices=[("Absolute extrema (closed region)", "d_abs"), ("Lagrange multipliers", "d_lag"),
           ("Critical points & 2nd derivative test", "d_crit"), ("Tangent planes & linearization", "d_tan"),
           ("Gradient & directional derivative", "d_grad"), ("Chain rule", "d_chain")])

N("d_abs", "Absolute extrema", "Ex 2",
  body="Use when: a continuous f on a closed, bounded region asks for absolute max/min.",
  steps=[r"Interior: solve $f_x = 0$, $f_y = 0$; keep points inside.",
         r"Each edge: substitute the edge ($x = 0$, $y = 4$, …) to get one variable; find its critical points on the edge.",
         r"Add every corner.",
         r"Evaluate $f$ at all candidates. Largest = max, smallest = min."],
  warn="The boundary is where most points are lost. Do every edge and every corner.",
  choices=[("Practice: rectangle (assigned)", "a1"), ("Practice: disk", "a2")])

N("d_lag", "Lagrange multipliers", "Ex 2",
  formula=[r"$∇f = λ ∇g$,  $g(x, y) = c$",
           r"$f_x = λ g_x$,  $f_y = λ g_y$,  $g = c$"],
  body="Use when: optimize f on a curve or surface g = c.",
  steps=[r"Write the system: one equation per variable, plus the constraint.",
         r"Eliminate $λ$ (divide or solve for it). Don't divide by zero: check that case.",
         r"Substitute into the constraint for the points.",
         r"Evaluate $f$ at every point; compare."],
  choices=[("Practice: 2 variables", "l1"), ("Practice: 3 variables", "l2")])

N("d_crit", "Critical points & 2nd derivative test", "Ex 2",
  formula=[r"$f_x = 0$,  $f_y = 0$",
           r"$D = f_{xx} f_{yy} − (f_{xy})^2$",
           r"$D > 0$, $f_{xx} > 0$: min.  $D > 0$, $f_{xx} < 0$: max",
           r"$D < 0$: saddle.  $D = 0$: no conclusion"],
  warn="2y + 6 = 0 gives y = −3, not 3. Check each solution in the equation.",
  choices=[("Practice", "c1")])

N("d_tan", "Tangent planes & linearization", "Ex 2",
  formula=[r"$z − z_0 = f_x(a, b)(x − a) + f_y(a, b)(y − b)$",
           r"$L(x, y) = f(a, b) + f_x(a, b)(x − a) + f_y(a, b)(y − b)$",
           r"Level surface $F = k$: normal $∇F$ at the point"],
  choices=[("Practice: graph", "t1"), ("Practice: level surface", "t2")])

N("d_grad", "Gradient & directional derivative", "Ex 2",
  formula=[r"$∇f = ⟨f_x, f_y⟩$",
           r"$D_{\bf{u}} f = ∇f · \bf{u}$,  $|\bf{u}| = 1$",
           r"Max rate $|∇f|$, in the direction of $∇f$",
           r"$∇f$ is normal to level curves"],
  warn="Normalize the direction first: divide by its length.",
  choices=[("Practice", "g1")])

N("d_chain", "Chain rule", "Ex 2",
  formula=[r"$\frac{∂z}{∂s} = \frac{∂z}{∂x}\frac{∂x}{∂s} + \frac{∂z}{∂y}\frac{∂y}{∂s}$"],
  steps=[r"Draw the tree: $z$ → $x, y$ → $s, t$.",
         r"One product per path, then add.",
         r"Find $x$ and $y$ at the given point before plugging in."],
  warn="A prior error was arithmetic in the final evaluation. Recompute x, y at the point.",
  choices=[("Practice", "g2")])

# ================================================================ UNIT 3: integrals
N("u3", "Multiple integrals", "Ex 3",
  body="You asked to treat triple integrals as covered; they're here for reference.",
  choices=[("Regions & reversing order", "i_order"), ("Polar", "i_polar"), ("Surface area", "i_sa"),
           ("Cylindrical", "i_cyl"), ("Spherical", "i_sph")])

N("i_order", "Regions & reversing order", "Ex 3",
  formula=[r"Type I: $∫_a^b ∫_{g_1(x)}^{g_2(x)} f dy dx$",
           r"Type II: $∫_c^d ∫_{h_1(y)}^{h_2(y)} f dx dy$"],
  steps=[r"Turn the limits into inequalities; sketch.",
         r"New outer variable: smallest to largest value.",
         r"Solve the boundaries for the new inner variable."],
  choices=[("Practice: region area", "i6"), ("Practice: reverse", "i1")])
N("i_polar", "Polar", "Ex 3",
  formula=[r"$x = r cos θ$,  $y = r sin θ$,  $dA = r dr dθ$"],
  warn="Don't forget the extra r.", choices=[("Practice", "i2")])
N("i_sa", "Surface area", "Ex 3",
  formula=[r"$A = ∬_R \sqrt{1 + f_x^2 + f_y^2} dA$"],
  body=r"Constant root ($z = 2x + 3y$): multiply by the area of $R$.",
  choices=[("Practice", "i3")])
N("i_cyl", "Cylindrical", "Ex 3",
  formula=[r"$dV = r dz dr dθ$", r"$z$: bottom → top;  $r$: 0 → edge;  $θ$: 0 → $2π$"],
  warn="Missing r was a recorded error (unverified since). Write dV first.",
  choices=[("Practice", "i4")])
N("i_sph", "Spherical", "Ex 3",
  formula=[r"$x = ρ sin φ cos θ$,  $y = ρ sin φ sin θ$,  $z = ρ cos φ$",
           r"$dV = ρ^2 sin φ dρ dφ dθ$",
           r"Cone $z = \sqrt{x^2 + y^2}$: $φ = \frac{π}{4}$"],
  choices=[("Practice", "i5")])

# ================================================================ PROBLEMS
problem("a1", "Absolute extrema", "Practice",
        [r"Find the absolute max and min of", r"$f(x, y) = x^2 + y^2 − 2x − 4y$",
         r"on $0 ≤ x ≤ 3$,  $0 ≤ y ≤ 4$."],
        [r"Interior: $(1, 2)$, $f = −5$",
         r"$x = 0$: $(0, 2)$, $f = −4$;  $x = 3$: $(3, 2)$, $f = −1$",
         r"$y = 0$: $(1, 0)$, $f = −1$;  $y = 4$: $(1, 4)$, $f = −1$",
         r"Corners: $f(0,0) = 0$, $f(3,0) = 3$, $f(0,4) = 0$, $f(3,4) = 3$",
         r"Max $3$ at $(3, 0)$ and $(3, 4)$;  min $−5$ at $(1, 2)$"])
problem("a2", "Absolute extrema on a disk", "Practice",
        [r"Find the absolute max and min of", r"$f = 2x^2 + y^2 − 4x$ on $x^2 + y^2 ≤ 4$."],
        [r"Interior: $(1, 0)$, $f = −2$",
         r"Boundary $y^2 = 4 − x^2$: $f = (x − 2)^2$, $−2 ≤ x ≤ 2$",
         r"Max $16$ at $(−2, 0)$;  min $−2$ at $(1, 0)$"])
problem("l1", "Lagrange, 2 variables", "Practice",
        [r"Max and min of $f = xy$ on $x^2 + 4y^2 = 8$."],
        [r"$y = 2λx$,  $x = 8λy$ → $x^2 = 4y^2$",
         r"$8y^2 = 8$: $y = ±1$, $x = ±2$",
         r"Max $2$ at $(2, 1)$, $(−2, −1)$;  min $−2$ at $(2, −1)$, $(−2, 1)$"])
problem("l2", "Lagrange, 3 variables", "Practice",
        [r"Max and min of $f = x + 2y + 2z$ on $x^2 + y^2 + z^2 = 9$."],
        [r"$⟨1, 2, 2⟩ = 2λ⟨x, y, z⟩$ → $⟨x, y, z⟩ ∥ ⟨1, 2, 2⟩$",
         r"Points $±(1, 2, 2)$",
         r"Max $9$ at $(1, 2, 2)$;  min $−9$ at $(−1, −2, −2)$"])
problem("c1", "Critical points", "Practice",
        [r"Classify the critical points of", r"$f = x^3 − 3x + y^2 + 6y$."],
        [r"$3x^2 − 3 = 0$, $2y + 6 = 0$: $x = ±1$, $y = −3$",
         r"$D = 6x · 2 − 0 = 12x$",
         r"$(1, −3)$: $D = 12 > 0$, $f_{xx} > 0$: local min",
         r"$(−1, −3)$: $D = −12$: saddle"])
problem("t1", "Tangent plane", "Practice",
        [r"Tangent plane to $z = x^2 y + 3y^2$ at $(1, 2)$."],
        [r"$f(1, 2) = 14$,  $f_x = 2xy = 4$,  $f_y = x^2 + 6y = 13$",
         r"$z − 14 = 4(x − 1) + 13(y − 2)$"])
problem("t2", "Tangent plane, level surface", "Practice",
        [r"Tangent plane to $x^2 + 2y^2 + 3z^2 = 6$ at $(1, 1, 1)$."],
        [r"$∇F = ⟨2x, 4y, 6z⟩ = ⟨2, 4, 6⟩$",
         r"$2(x − 1) + 4(y − 1) + 6(z − 1) = 0$",
         r"$x + 2y + 3z = 6$"])
problem("g1", "Directional derivative", "Practice",
        [r"$f = x^2 y − 3y$ at $(2, 1)$, toward $⟨3, 4⟩$.", r"Also: the maximum rate and its direction."],
        [r"$∇f = ⟨2xy, x^2 − 3⟩ = ⟨4, 1⟩$",
         r"$\bf{u} = ⟨\frac{3}{5}, \frac{4}{5}⟩$: $D_{\bf{u}} f = \frac{16}{5}$",
         r"Max rate $\sqrt{17}$, direction $⟨4, 1⟩$"])
problem("g2", "Chain rule", "Practice",
        [r"$z = x^2 + xy$,  $x = st$,  $y = s + t$.", r"Find $\frac{∂z}{∂s}$ at $s = 1$, $t = 2$."],
        [r"At the point: $x = 2$, $y = 3$",
         r"$z_x = 2x + y = 7$,  $z_y = x = 2$",
         r"$x_s = t = 2$,  $y_s = 1$",
         r"$\frac{∂z}{∂s} = 7 · 2 + 2 · 1 = 16$"])
problem("v1", "Plane through 3 points", "Practice",
        [r"Plane through $P(1, 0, 2)$, $Q(2, 1, 0)$, $R(0, 3, 1)$,", r"and the area of triangle $PQR$."],
        [r"$\bf{PQ} = ⟨1, 1, −2⟩$,  $\bf{PR} = ⟨−1, 3, −1⟩$",
         r"$\bf{n} = ⟨5, 3, 4⟩$",
         r"$5x + 3y + 4z = 13$",
         r"Area $= \frac{1}{2}\sqrt{50} = \frac{5\sqrt{2}}{2}$"])
problem("v2", "Line meets plane", "Practice",
        [r"Where does $\bf{r} = ⟨1, 2, 3⟩ + t⟨2, −1, 1⟩$ meet $x + y + z = 12$?"],
        [r"$(1 + 2t) + (2 − t) + (3 + t) = 12$ → $6 + 2t = 12$",
         r"$t = 3$:  $(7, −1, 6)$"])
problem("v3", "Two lines", "Practice",
        [r"Parallel, intersecting or skew?",
         r"$L_1$: $⟨1, 0, 0⟩ + t⟨1, 1, 1⟩$",
         r"$L_2$: $⟨0, 1, 2⟩ + s⟨2, 1, 0⟩$"],
        [r"Directions aren't multiples: not parallel",
         r"$z$: $t = 2$;  $y$: $t = 1 + s$ → $s = 1$",
         r"$x$: $1 + 2 = 3$ but $2s = 2$: fails",
         r"Skew"])
problem("v4", "Arc length", "Practice",
        [r"Length of $\bf{r} = ⟨2t, t^2, ln t⟩$, $1 ≤ t ≤ e$."],
        [r"$|\bf{r}'| = \sqrt{4 + 4t^2 + \frac{1}{t^2}} = 2t + \frac{1}{t}$",
         r"$L = [t^2 + ln t]_1^e = e^2$"])
problem("v5", "Curve of intersection", "Practice",
        [r"Parameterize the intersection of", r"$x^2 + y^2 = 4$ and $z = x + y$."],
        [r"$\bf{r}(t) = ⟨2 cos t, 2 sin t, 2 cos t + 2 sin t⟩$",
         r"$0 ≤ t ≤ 2π$"])
problem("v6", "Tangent line", "Practice",
        [r"Tangent line to $\bf{r} = ⟨t^2, t^3, t⟩$ at $t = 1$."],
        [r"Point $(1, 1, 1)$,  $\bf{r}'(1) = ⟨2, 3, 1⟩$",
         r"$\bf{L}(s) = ⟨1 + 2s, 1 + 3s, 1 + s⟩$"])
problem("v7", "Unit tangent", "Practice",
        [r"$\bf{T}(t)$ for $\bf{r} = ⟨3 cos t, 3 sin t, 4t⟩$."],
        [r"$\bf{r}' = ⟨−3 sin t, 3 cos t, 4⟩$,  $|\bf{r}'| = 5$",
         r"$\bf{T} = \frac{1}{5}⟨−3 sin t, 3 cos t, 4⟩$"])
problem("i1", "Reverse the order", "Practice",
        [r"$∫_0^1 ∫_x^1 e^{y^2} dy dx$"],
        [r"Region: $0 ≤ x ≤ y$, $0 ≤ y ≤ 1$",
         r"$∫_0^1 ∫_0^y e^{y^2} dx dy = ∫_0^1 y e^{y^2} dy$",
         r"$= \frac{1}{2}(e − 1)$"])
problem("i2", "Polar", "Practice",
        [r"$∬_D e^{−(x^2 + y^2)} dA$, $D$: disk of radius 2."],
        [r"$∫_0^{2π} ∫_0^2 e^{−r^2} r dr dθ$",
         r"$= π(1 − e^{−4})$"])
problem("i3", "Surface area", "Practice",
        [r"Area of the part of $z = x^2 + y^2$ below $z = 1$."],
        [r"$\sqrt{1 + 4r^2}$ over $r ≤ 1$",
         r"$∫_0^{2π} ∫_0^1 \sqrt{1 + 4r^2} r dr dθ = \frac{π}{6}(5\sqrt{5} − 1)$"])
problem("i4", "Cylindrical volume", "Practice",
        [r"Volume below $z = 4 − x^2 − y^2$, above $z = 0$."],
        [r"$∫_0^{2π} ∫_0^2 (4 − r^2) r dr dθ = 8π$"])
problem("i5", "Spherical volume", "Practice",
        [r"Volume inside $x^2 + y^2 + z^2 = 9$, above $z = \sqrt{x^2 + y^2}$."],
        [r"$∫_0^{2π} ∫_0^{π/4} ∫_0^3 ρ^2 sin φ dρ dφ dθ$",
         r"$= 18π(1 − \frac{\sqrt{2}}{2})$"])
problem("i6", "Region area", "Practice",
        [r"Area between $y = x^2$ and $y = 2x$."],
        [r"Meet at $x = 0, 2$; $2x$ on top",
         r"$∫_0^2 ∫_{x^2}^{2x} dy dx = \frac{4}{3}$"])

# ================================================================ PHASE A: gaps
N("gaps", "Gap problems (Phase A)", "Practice",
  body="In order: the gaps from your sessions.",
  choices=[("1. Absolute extrema: rectangle", "a1"), ("2. Absolute extrema: disk", "a2"),
           ("3. Lagrange: 2 variables", "l1"), ("4. Lagrange: 3 variables", "l2"),
           ("5. Tangent plane", "t1"), ("6. Tangent plane, level surface", "t2"),
           ("7. Plane through 3 points", "v1"), ("8. Two lines", "v3")])

# ================================================================ PHASE B: mixed diagnostic (no labels)
DIAG = ["g2", "v2", "c1", "i1", "v4", "l1", "g1", "a2", "i2", "v6"]
N("diag", "Mixed diagnostic", "Final",
  body="No method names. Note time and hints for each. Correct only if solved without substantive hints.",
  choices=[(f"Problem {i}", f"q{i}") for i in range(1, len(DIAG) + 1)])
for i, src in enumerate(DIAG, 1):
    node = T.nodes[src]
    N(f"q{i}", f"Problem {i}", "Final", formula=node["formula"].split("\n"),
      choices=[("Show answer", src + "_ans")])

# ================================================================ PHASE D: timed mini-exam
MINI = ["a1", "v1", "t2", "l2", "v7", "i6"]
N("mini", "Timed mini-exam", "Final",
  body="Six problems, 45 minutes, no notes. Check answers only at the end.",
  choices=[(f"Problem {i}", f"x{i}") for i in range(1, len(MINI) + 1)])
for i, src in enumerate(MINI, 1):
    node = T.nodes[src]
    N(f"x{i}", f"Problem {i}", "Final", formula=node["formula"].split("\n"),
      choices=[("Show answer", src + "_ans")])

# ================================================================ MISTAKES
N("mistakes", "My mistakes", "Mistakes",
  choices=[("Cross products & planes", "mk1"), ("Chain-rule arithmetic", "mk2"),
           ("Negative solutions", "mk3"), ("Jacobian r", "mk4"), ("Boundary checking", "mk5")])
N("mk1", "Cross products & planes", "Mistakes",
  body="Early sign and setup errors. Dot n with both vectors; plug every point into the plane.")
N("mk2", "Chain-rule arithmetic", "Mistakes",
  body="Setup was right, evaluation wasn't. Find x and y at the point first, then multiply.")
N("mk3", "Negative solutions", "Mistakes",
  formula=[r"$2y + 6 = 0$ → $y = −3$"],
  body="Substitute each solution back into its equation.")
N("mk4", "Jacobian r", "Mistakes",
  body="Omitted r in a cylindrical integral (answer matched by coincidence). Unverified since. Write dV = r dz dr dθ before the limits.")
N("mk5", "Boundary checking", "Mistakes",
  body="Absolute extrema: every edge and every corner, not just interior critical points.")

# ================================================================ FORMULAS
N("formulas", "Formula sheet", "Formulas",
  formula=[r"$\bf{r}(t) = \bf{r}_0 + t\bf{v}$;  $A(x − x_0) + B(y − y_0) + C(z − z_0) = 0$",
           r"Area $= \frac{1}{2}|\bf{a} × \bf{b}|$",
           r"$\bf{T} = \frac{\bf{r}'}{|\bf{r}'|}$,  $L = ∫_a^b |\bf{r}'(t)| dt$",
           r"$D_{\bf{u}} f = ∇f · \bf{u}$",
           r"$z − z_0 = f_x(x − a) + f_y(y − b)$",
           r"$D = f_{xx} f_{yy} − (f_{xy})^2$",
           r"$∇f = λ∇g$,  $g = c$",
           r"$dA = r dr dθ$",
           r"$A = ∬ \sqrt{1 + f_x^2 + f_y^2} dA$",
           r"$dV = r dz dr dθ$",
           r"$dV = ρ^2 sin φ dρ dφ dθ$"])

# ================================================================ PLAN & STATUS
N("plan", "Plan & status", "Plan",
  choices=[("Order for today", "p_order"), ("Where you stand", "p_status"), ("About the final", "p_context")])
N("p_order", "Order for today", "Plan",
  steps=["Gap problems: extrema, Lagrange, tangent planes, geometry.",
         "Mixed diagnostic: 10 problems, no hints; mark each right or wrong.",
         "Redo misses with the matching practice problem.",
         "Timed mini-exam, then the formula sheet."],
  body="Target: 80% independent on the diagnostic.")
N("p_status", "Where you stand", "Plan",
  body=["Shown correct: partial derivatives, a directional derivative, linear approximation, rectangular, nonrectangular and polar double integrals, reversing order, surface area, arc length, unit tangent.",
        "Not yet verified: absolute extrema on a closed region, Lagrange multipliers, line/plane geometry in mixed form, triple integrals (Jacobian r).",
        "Individual successes aren't comprehensive mastery; the mixed diagnostic is the real test."])
N("p_context", "About the final", "Plan",
  body=["December 10, 2026, 4:00 PM.",
        "Coverage assumed from the three WebAssign practice sets. The exact distribution and weighting are unknown."])

# ================================================================ icons
T.icons({
    "a1": "play.circle", "gaps": "scope", "diag": "shuffle", "mini": "timer",
    "u1": "arrow.up.right", "u2": "chart.xyaxis.line", "u3": "square.grid.2x2",
    "mistakes": "exclamationmark.triangle", "formulas": "function", "plan": "map",
    "v_cross": "multiply", "v_line": "line.diagonal", "v_plane": "square.on.square", "v_inter": "plus.viewfinder",
    "v_curve": "point.topleft.down.curvedto.point.bottomright.up", "d_abs": "arrow.up.and.down",
    "d_lag": "link", "d_crit": "dot.circle", "d_tan": "square.3.layers.3d", "d_grad": "location.north",
    "d_chain": "arrow.triangle.branch", "i_order": "arrow.left.arrow.right", "i_polar": "circle.dashed",
    "i_sa": "square.3.layers.3d", "i_cyl": "cylinder", "i_sph": "globe",
})

if __name__ == "__main__":
    T.main(os.path.join(os.path.dirname(__file__), "..", "Calc3FinalTutor", "tutor.json"))

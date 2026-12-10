#!/usr/bin/env python3
r"""Builds Calc3FinalTutor/tutor.json: MATH 2630 Calculus III final (Fall 2026), watch app.

One screen per problem type (formulas, when to use it, steps, the usual pitfall)
and one worked example for each. Node format and math markup: see tools/treelib.py.
Every example is checked by tools/verify_calc3final.py (SymPy).

Run:  python3 tools/build_calc3final_tree.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from treelib import Tree  # noqa: E402

T = Tree()
N = T.N


def topic(tid, title, tag, example, formula=None, body=None, steps=None, warn=None):
    """A problem type with a link to its single worked example."""
    N(tid, title, tag, formula=formula, body=body, steps=steps, warn=warn,
      choices=[("Example", tid + "_ex")])
    problem_lines, solution_lines = example
    N(tid + "_ex", "Example", tag, formula=problem_lines + ["Solution:"] + solution_lines)


# ================================================================ HOME
N("root", "Calc 3 Final", "Final",
  choices=[("Vectors & geometry", "u1"), ("Derivatives & optimization", "u2"), ("Multiple integrals", "u3")])

N("u1", "Vectors & geometry", "Ex 1",
  choices=[("Dot & cross products", "v_cross"), ("Lines", "v_line"), ("Planes", "v_plane"),
           ("Line meets plane", "v_lp"), ("Two lines: parallel, meet, skew", "v_ll"),
           ("Tangent line to a curve", "v_tan"), ("Unit tangent", "v_T"), ("Arc length", "v_len"),
           ("Curve of intersection", "v_int")])
N("u2", "Derivatives & optimization", "Ex 2",
  choices=[("Absolute extrema (closed region)", "d_abs"), ("Lagrange multipliers", "d_lag"),
           ("Critical points & 2nd derivative test", "d_crit"), ("Tangent plane to z = f(x, y)", "d_tan"),
           ("Tangent plane to a level surface", "d_lev"), ("Gradient & directional derivative", "d_grad"),
           ("Chain rule", "d_chain")])
N("u3", "Multiple integrals", "Ex 3",
  choices=[("Reversing the order", "i_order"), ("Polar", "i_polar"), ("Surface area", "i_sa"),
           ("Cylindrical", "i_cyl"), ("Spherical", "i_sph")])

# ================================================================ UNIT 1
topic("v_cross", "Dot & cross products", "Ex 1",
      formula=[r"$\bf{a} · \bf{b} = a_1 b_1 + a_2 b_2 + a_3 b_3$;  $= 0$ ⟺ orthogonal",
               r"$\bf{a} × \bf{b} = ⟨a_2 b_3 − a_3 b_2, a_3 b_1 − a_1 b_3, a_1 b_2 − a_2 b_1⟩$",
               r"Triangle area $= \frac{1}{2} |\bf{a} × \bf{b}|$"],
      body="Use the cross product for a vector perpendicular to two directions, and for areas.",
      steps=[r"Write both vectors under $\bf{i}$, $\bf{j}$, $\bf{k}$.",
             r"Expand; the middle component gets a minus sign.",
             r"Check: the result dotted with each vector is 0."],
      warn="Most errors are signs in the middle component.",
      example=([r"$\bf{a} = ⟨1, 1, −2⟩$,  $\bf{b} = ⟨−1, 3, −1⟩$: find $\bf{a} × \bf{b}$ and the triangle area."],
               [r"$\bf{a} × \bf{b} = ⟨5, 3, 4⟩$",
                r"Check: $⟨5, 3, 4⟩ · \bf{a} = 0$,  $⟨5, 3, 4⟩ · \bf{b} = 0$",
                r"Area $= \frac{1}{2}\sqrt{50} = \frac{5\sqrt{2}}{2}$"]))

topic("v_line", "Lines", "Ex 1",
      formula=[r"$\bf{r}(t) = \bf{r}_0 + t\bf{v}$",
               r"$x = x_0 + at$,  $y = y_0 + bt$,  $z = z_0 + ct$",
               r"Symmetric: $\frac{x − x_0}{a} = \frac{y − y_0}{b} = \frac{z − z_0}{c}$"],
      body="A line needs one point and one direction. Parallel to a line: reuse its direction. Perpendicular to a plane: use the plane's normal.",
      steps=[r"Find a point $\bf{r}_0$.", r"Find a direction $\bf{v}$ (from two points: subtract).",
             r"Write $\bf{r}_0 + t\bf{v}$, then the other forms if asked."],
      example=([r"Line through $P(1, 0, 2)$ and $Q(2, 1, 0)$."],
               [r"$\bf{v} = Q − P = ⟨1, 1, −2⟩$",
                r"$\bf{r}(t) = ⟨1 + t, t, 2 − 2t⟩$",
                r"$x − 1 = y = \frac{z − 2}{−2}$"]))

topic("v_plane", "Planes", "Ex 1",
      formula=[r"$A(x − x_0) + B(y − y_0) + C(z − z_0) = 0$",
               r"Normal $\bf{n} = ⟨A, B, C⟩$",
               r"Three points: $\bf{n} = \bf{PQ} × \bf{PR}$"],
      body="A plane needs one point and a normal vector.",
      steps=[r"Get two direction vectors in the plane.", r"Cross them for $\bf{n}$.",
             r"Use one point; check the others satisfy the equation."],
      warn="Plug every given point into the final equation.",
      example=([r"Plane through $P(1, 0, 2)$, $Q(2, 1, 0)$, $R(0, 3, 1)$."],
               [r"$\bf{PQ} = ⟨1, 1, −2⟩$,  $\bf{PR} = ⟨−1, 3, −1⟩$",
                r"$\bf{n} = ⟨5, 3, 4⟩$",
                r"$5(x − 1) + 3y + 4(z − 2) = 0$ → $5x + 3y + 4z = 13$"]))

topic("v_lp", "Line meets plane", "Ex 1",
      body="Substitute the line's coordinates into the plane and solve for the parameter.",
      steps=[r"Write $x(t)$, $y(t)$, $z(t)$ from the line.", r"Substitute into the plane; solve for $t$.",
             r"Put $t$ back into the line for the point."],
      example=([r"Where does $\bf{r} = ⟨1, 2, 3⟩ + t⟨2, −1, 1⟩$ meet $x + y + z = 12$?"],
               [r"$(1 + 2t) + (2 − t) + (3 + t) = 12$ → $t = 3$",
                r"Point $(7, −1, 6)$"]))

topic("v_ll", "Two lines", "Ex 1",
      body="Parallel if the directions are multiples. Otherwise they either meet or are skew.",
      steps=[r"Compare directions: multiples → parallel.",
             r"Set $\bf{r}_1(t) = \bf{r}_2(s)$; solve two of the equations.",
             r"Test the third: works → they meet; fails → skew."],
      example=([r"$L_1$: $⟨1, 0, 0⟩ + t⟨1, 1, 1⟩$,  $L_2$: $⟨0, 1, 2⟩ + s⟨2, 1, 0⟩$"],
               [r"Directions aren't multiples: not parallel",
                r"$z$: $t = 2$;  $y$: $t = 1 + s$ → $s = 1$",
                r"$x$: $1 + t = 3$ but $2s = 2$: fails",
                r"Skew"]))

topic("v_tan", "Tangent line to a curve", "Ex 1",
      formula=[r"$\bf{L}(s) = \bf{r}(t_0) + s \bf{r}'(t_0)$"],
      body="The derivative at the point gives the direction.",
      steps=[r"Find the point $\bf{r}(t_0)$.", r"Differentiate; evaluate $\bf{r}'(t_0)$.", r"Write the line."],
      example=([r"Tangent line to $\bf{r} = ⟨t^2, t^3, t⟩$ at $t = 1$."],
               [r"$\bf{r}(1) = ⟨1, 1, 1⟩$,  $\bf{r}'(1) = ⟨2, 3, 1⟩$",
                r"$\bf{L}(s) = ⟨1 + 2s, 1 + 3s, 1 + s⟩$"]))

topic("v_T", "Unit tangent", "Ex 1",
      formula=[r"$\bf{T}(t) = \frac{\bf{r}'(t)}{|\bf{r}'(t)|}$"],
      body="Direction of motion, scaled to length 1.",
      steps=[r"Differentiate $\bf{r}$.", r"Find its length; simplify.", r"Divide."],
      example=([r"$\bf{T}(t)$ for $\bf{r} = ⟨3 cos t, 3 sin t, 4t⟩$."],
               [r"$\bf{r}' = ⟨−3 sin t, 3 cos t, 4⟩$,  $|\bf{r}'| = \sqrt{9 + 16} = 5$",
                r"$\bf{T} = \frac{1}{5}⟨−3 sin t, 3 cos t, 4⟩$"]))

topic("v_len", "Arc length", "Ex 1",
      formula=[r"$L = ∫_a^b |\bf{r}'(t)| dt = ∫_a^b \sqrt{x'^2 + y'^2 + z'^2} dt$"],
      body="Simplify the speed first; it's often a perfect square.",
      steps=[r"Differentiate each component.", r"Square, add, simplify under the root.", r"Integrate."],
      example=([r"Length of $\bf{r} = ⟨2t, t^2, ln t⟩$, $1 ≤ t ≤ e$."],
               [r"$|\bf{r}'| = \sqrt{4 + 4t^2 + \frac{1}{t^2}} = 2t + \frac{1}{t}$",
                r"$L = [t^2 + ln t]_1^e = e^2$"]))

topic("v_int", "Curve of intersection", "Ex 1",
      body="Parameterize the simpler surface, then solve the other for the remaining coordinate.",
      steps=[r"Circle $x^2 + y^2 = a^2$: $x = a cos t$, $y = a sin t$.",
             r"Get $z$ from the other surface.", r"State the $t$ interval."],
      example=([r"Intersection of $x^2 + y^2 = 4$ and $z = x + y$."],
               [r"$\bf{r}(t) = ⟨2 cos t, 2 sin t, 2 cos t + 2 sin t⟩$,  $0 ≤ t ≤ 2π$"]))

# ================================================================ UNIT 2
topic("d_abs", "Absolute extrema", "Ex 2",
      body="A continuous function on a closed, bounded region has an absolute max and min. They occur at interior critical points or on the boundary.",
      steps=[r"Interior: solve $f_x = 0$, $f_y = 0$; keep points inside.",
             r"Each edge: substitute the edge to get one variable; find its critical points.",
             r"Add every corner.",
             r"Evaluate $f$ at all candidates. Largest = max, smallest = min."],
      warn="Check every edge and every corner.",
      example=([r"$f = x^2 + y^2 − 2x − 4y$ on $0 ≤ x ≤ 3$, $0 ≤ y ≤ 4$."],
               [r"Interior: $(1, 2)$, $f = −5$",
                r"$x = 0$: $(0, 2)$, $f = −4$;  $x = 3$: $(3, 2)$, $f = −1$",
                r"$y = 0$: $(1, 0)$, $f = −1$;  $y = 4$: $(1, 4)$, $f = −1$",
                r"Corners: $0$, $3$, $0$, $3$",
                r"Max $3$ at $(3, 0)$, $(3, 4)$;  min $−5$ at $(1, 2)$"]))

topic("d_lag", "Lagrange multipliers", "Ex 2",
      formula=[r"$∇f = λ ∇g$,  $g(x, y) = c$",
               r"$f_x = λ g_x$,  $f_y = λ g_y$,  $g = c$"],
      body="Optimizes f along a curve or surface g = c. At the extremes, the two gradients are parallel.",
      steps=[r"One equation per variable, plus the constraint.",
             r"Eliminate $λ$; check any case where you'd divide by zero.",
             r"Substitute into the constraint for the points.",
             r"Evaluate $f$ at each; compare."],
      example=([r"Max and min of $f = xy$ on $x^2 + 4y^2 = 8$."],
               [r"$y = 2λx$,  $x = 8λy$ → $x^2 = 4y^2$",
                r"$8y^2 = 8$: $y = ±1$, $x = ±2$",
                r"Max $2$ at $(2, 1)$, $(−2, −1)$;  min $−2$ at $(2, −1)$, $(−2, 1)$"]))

topic("d_crit", "Critical points & 2nd derivative test", "Ex 2",
      formula=[r"$f_x = 0$,  $f_y = 0$",
               r"$D = f_{xx} f_{yy} − (f_{xy})^2$",
               r"$D > 0$, $f_{xx} > 0$: min.  $D > 0$, $f_{xx} < 0$: max",
               r"$D < 0$: saddle.  $D = 0$: no conclusion"],
      body="Finds and classifies local maxima, minima and saddle points.",
      steps=[r"Solve $f_x = 0$ and $f_y = 0$ together.", r"Compute $f_{xx}$, $f_{yy}$, $f_{xy}$.",
             r"Evaluate $D$ at each point and classify."],
      warn="Check each solution in its equation; signs are easy to lose.",
      example=([r"Classify the critical points of $f = x^3 − 3x + y^2 + 6y$."],
               [r"$3x^2 − 3 = 0$, $2y + 6 = 0$: $x = ±1$, $y = −3$",
                r"$D = 12x$",
                r"$(1, −3)$: $D = 12 > 0$, $f_{xx} > 0$: local min",
                r"$(−1, −3)$: $D = −12$: saddle"]))

topic("d_tan", "Tangent plane to z = f(x, y)", "Ex 2",
      formula=[r"$z − z_0 = f_x(a, b)(x − a) + f_y(a, b)(y − b)$",
               r"Linearization $L(x, y) = f(a, b) + f_x(x − a) + f_y(y − b)$"],
      body="The plane that best fits the surface at a point; L approximates f nearby.",
      steps=[r"Find $z_0 = f(a, b)$.", r"Find $f_x$ and $f_y$ at $(a, b)$.", r"Write the plane."],
      example=([r"Tangent plane to $z = x^2 y + 3y^2$ at $(1, 2)$."],
               [r"$f(1, 2) = 14$,  $f_x = 2xy = 4$,  $f_y = x^2 + 6y = 13$",
                r"$z − 14 = 4(x − 1) + 13(y − 2)$"]))

topic("d_lev", "Tangent plane to a level surface", "Ex 2",
      formula=[r"$F(x, y, z) = k$: normal $∇F(x_0, y_0, z_0)$",
               r"$F_x(x − x_0) + F_y(y − y_0) + F_z(z − z_0) = 0$"],
      body="The gradient is perpendicular to level surfaces, so it's the plane's normal.",
      steps=[r"Compute $∇F$.", r"Evaluate at the point.", r"Write the plane with that normal."],
      example=([r"Tangent plane to $x^2 + 2y^2 + 3z^2 = 6$ at $(1, 1, 1)$."],
               [r"$∇F = ⟨2x, 4y, 6z⟩ = ⟨2, 4, 6⟩$",
                r"$2(x − 1) + 4(y − 1) + 6(z − 1) = 0$ → $x + 2y + 3z = 6$"]))

topic("d_grad", "Gradient & directional derivative", "Ex 2",
      formula=[r"$∇f = ⟨f_x, f_y⟩$",
               r"$D_{\bf{u}} f = ∇f · \bf{u}$,  $|\bf{u}| = 1$",
               r"Max rate $|∇f|$, in the direction of $∇f$"],
      body="The directional derivative is the rate of change of f in a chosen direction.",
      steps=[r"Compute $∇f$ at the point.", r"Make the direction a unit vector.", r"Dot them."],
      warn="Divide the direction by its length first.",
      example=([r"$f = x^2 y − 3y$ at $(2, 1)$, toward $⟨3, 4⟩$."],
               [r"$∇f = ⟨2xy, x^2 − 3⟩ = ⟨4, 1⟩$",
                r"$\bf{u} = ⟨\frac{3}{5}, \frac{4}{5}⟩$: $D_{\bf{u}} f = \frac{16}{5}$",
                r"Max rate $\sqrt{17}$, direction $⟨4, 1⟩$"]))

topic("d_chain", "Chain rule", "Ex 2",
      formula=[r"$\frac{∂z}{∂s} = \frac{∂z}{∂x}\frac{∂x}{∂s} + \frac{∂z}{∂y}\frac{∂y}{∂s}$"],
      body="z depends on s through x and y; add the contribution along each path.",
      steps=[r"Draw the tree: $z$ → $x, y$ → $s, t$.", r"One product per path, then add.",
             r"Find $x$ and $y$ at the point before plugging in."],
      example=([r"$z = x^2 + xy$, $x = st$, $y = s + t$: $\frac{∂z}{∂s}$ at $s = 1$, $t = 2$."],
               [r"$x = 2$,  $y = 3$",
                r"$z_x = 2x + y = 7$,  $z_y = x = 2$,  $x_s = t = 2$,  $y_s = 1$",
                r"$\frac{∂z}{∂s} = 7 · 2 + 2 · 1 = 16$"]))

# ================================================================ UNIT 3
topic("i_order", "Reversing the order", "Ex 3",
      formula=[r"Type I: $∫_a^b ∫_{g_1(x)}^{g_2(x)} f dy dx$",
               r"Type II: $∫_c^d ∫_{h_1(y)}^{h_2(y)} f dx dy$"],
      body="Use it when the inner integral can't be done in the given order.",
      steps=[r"Turn the limits into inequalities; sketch the region.",
             r"New outer variable: smallest to largest value.",
             r"Solve the boundaries for the new inner variable."],
      example=([r"$∫_0^1 ∫_x^1 e^{y^2} dy dx$"],
               [r"Region: $0 ≤ x ≤ y$, $0 ≤ y ≤ 1$",
                r"$∫_0^1 ∫_0^y e^{y^2} dx dy = ∫_0^1 y e^{y^2} dy = \frac{1}{2}(e − 1)$"]))

topic("i_polar", "Polar", "Ex 3",
      formula=[r"$x = r cos θ$,  $y = r sin θ$,  $x^2 + y^2 = r^2$",
               r"$dA = r dr dθ$"],
      body="For disks, rings and anything with x² + y².",
      steps=[r"Describe the region with $r$ and $θ$.", r"Convert the integrand.", r"Multiply by $r$; integrate."],
      warn="Don't forget the extra r.",
      example=([r"$∬_D e^{−(x^2 + y^2)} dA$, $D$: disk of radius 2."],
               [r"$∫_0^{2π} ∫_0^2 e^{−r^2} r dr dθ = π(1 − e^{−4})$"]))

topic("i_sa", "Surface area", "Ex 3",
      formula=[r"$A = ∬_R \sqrt{1 + f_x^2 + f_y^2} dA$"],
      body="Area of the surface z = f(x, y) over the region R below it. A constant root just multiplies the area of R.",
      steps=[r"Compute $f_x$, $f_y$.", r"Find $R$, the shadow on the $xy$-plane.",
             r"If the root has $x^2 + y^2$, switch to polar."],
      example=([r"Area of the part of $z = x^2 + y^2$ below $z = 1$."],
               [r"$\sqrt{1 + 4r^2}$ over $r ≤ 1$",
                r"$∫_0^{2π} ∫_0^1 \sqrt{1 + 4r^2} r dr dθ = \frac{π}{6}(5\sqrt{5} − 1)$"]))

topic("i_cyl", "Cylindrical", "Ex 3",
      formula=[r"$x = r cos θ$,  $y = r sin θ$,  $z = z$",
               r"$dV = r dz dr dθ$"],
      body="For solids round about the z-axis: cylinders, paraboloids, cones.",
      steps=[r"$z$: bottom surface → top surface.", r"$r$: 0 → edge of the shadow.",
             r"$θ$: 0 → $2π$ unless cut."],
      warn="Write dV = r dz dr dθ before the limits.",
      example=([r"Volume below $z = 4 − x^2 − y^2$, above $z = 0$."],
               [r"$∫_0^{2π} ∫_0^2 (4 − r^2) r dr dθ = 8π$"]))

topic("i_sph", "Spherical", "Ex 3",
      formula=[r"$x = ρ sin φ cos θ$,  $y = ρ sin φ sin θ$,  $z = ρ cos φ$",
               r"$dV = ρ^2 sin φ dρ dφ dθ$",
               r"Cone $z = \sqrt{x^2 + y^2}$: $φ = \frac{π}{4}$"],
      body="For balls, cones and anything with x² + y² + z².",
      steps=[r"$ρ$: origin out to the surface.", r"$φ$: from the $z$-axis down (0 to π).",
             r"$θ$: around the $z$-axis."],
      example=([r"Volume inside $x^2 + y^2 + z^2 = 9$, above $z = \sqrt{x^2 + y^2}$."],
               [r"$∫_0^{2π} ∫_0^{π/4} ∫_0^3 ρ^2 sin φ dρ dφ dθ = 18π(1 − \frac{\sqrt{2}}{2})$"]))

# ================================================================ icons
T.icons({
    "u1": "arrow.up.right", "u2": "chart.xyaxis.line", "u3": "square.grid.2x2",
    "v_cross": "multiply", "v_line": "line.diagonal", "v_plane": "square.on.square", "v_lp": "plus.viewfinder",
    "v_ll": "arrow.triangle.branch", "v_tan": "arrow.up.right.circle", "v_T": "location.north",
    "v_len": "ruler", "v_int": "circle.dashed", "d_abs": "arrow.up.and.down", "d_lag": "link",
    "d_crit": "dot.circle", "d_tan": "square.3.layers.3d", "d_lev": "square.stack.3d.up",
    "d_grad": "location.north.line", "d_chain": "arrow.triangle.branch", "i_order": "arrow.left.arrow.right",
    "i_polar": "circle.dashed", "i_sa": "square.3.layers.3d", "i_cyl": "cylinder", "i_sph": "globe",
})

if __name__ == "__main__":
    T.main(os.path.join(os.path.dirname(__file__), "..", "Calc3FinalTutor", "tutor.json"))

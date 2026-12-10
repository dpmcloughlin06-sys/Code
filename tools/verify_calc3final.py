#!/usr/bin/env python3
"""Checks every answer in the Calc3 Final app (pip install sympy).
Run: python3 tools/verify_calc3final.py   (exits non-zero on any failure)
"""
from sympy import *
x, y, z, t, s, lam = symbols('x y z t s lambda', real=True)
r, th, ph, rho = symbols('r theta phi rho', nonnegative=True)
ok = True


def need(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok &= bool(cond)


def rect_extrema(f, x0, x1, y0, y1):
    """Candidates: interior critical points, edge critical points, corners."""
    pts = set()
    for sol in solve([diff(f, x), diff(f, y)], [x, y], dict=True):
        if x0 <= sol[x] <= x1 and y0 <= sol[y] <= y1:
            pts.add((sol[x], sol[y]))
    for X in (x0, x1):
        for c in solve(diff(f.subs(x, X), y), y):
            if y0 <= c <= y1: pts.add((X, c))
    for Y in (y0, y1):
        for c in solve(diff(f.subs(y, Y), x), x):
            if x0 <= c <= x1: pts.add((c, Y))
    pts |= {(x0, y0), (x0, y1), (x1, y0), (x1, y1)}
    vals = {p: f.subs({x: p[0], y: p[1]}) for p in pts}
    return vals


# ---- Exam 2: absolute extrema
f = x**2 + y**2 - 2*x - 4*y
v = rect_extrema(f, 0, 3, 0, 4)
need("A1 max 3 at (3,0),(3,4)", max(v.values()) == 3 and {p for p in v if v[p] == 3} == {(3, 0), (3, 4)})
need("A1 min -5 at (1,2)", min(v.values()) == -5 and {p for p in v if v[p] == -5} == {(1, 2)})
need("A1 edge minima", f.subs({x: 0, y: 2}) == -4 and f.subs({x: 1, y: 0}) == -1 and f.subs({x: 3, y: 2}) == -1 and f.subs({x: 1, y: 4}) == -1)
f = 2*x**2 + y**2 - 4*x
need("A2 interior (1,0) = -2", solve([diff(f, x), diff(f, y)], [x, y], dict=True) == [{x: 1, y: 0}] and f.subs({x: 1, y: 0}) == -2)
g = f.subs(y**2, 4 - x**2).subs(y, sqrt(4 - x**2))
need("A2 boundary = (x-2)^2", expand(g) == expand((x - 2)**2))
need("A2 max 16 at (-2,0), boundary min 0 at (2,0)", g.subs(x, -2) == 16 and g.subs(x, 2) == 0)
# ---- Lagrange
sols = solve([y - lam*2*x, x - lam*8*y, x**2 + 4*y**2 - 8], [x, y, lam], dict=True)
vals = sorted({(x*y).subs(S) for S in sols})
need("L1 xy on x^2+4y^2=8: values -2, 2", vals == [-2, 2])
need("L1 max points", {(S[x], S[y]) for S in sols if (x*y).subs(S) == 2} == {(2, 1), (-2, -1)})
sols = solve([1 - 2*lam*x, 2 - 2*lam*y, 2 - 2*lam*z, x**2 + y**2 + z**2 - 9], [x, y, z, lam], dict=True)
vals = {S[x] + 2*S[y] + 2*S[z]: (S[x], S[y], S[z]) for S in sols}
need("L2 max 9 at (1,2,2), min -9 at (-1,-2,-2)", vals == {9: (1, 2, 2), -9: (-1, -2, -2)})
# ---- tangent planes, gradient, chain rule, critical points
f = x**2*y + 3*y**2
need("T1 f(1,2)=14, fx=4, fy=13", (f.subs({x: 1, y: 2}), diff(f, x).subs({x: 1, y: 2}), diff(f, y).subs({x: 1, y: 2})) == (14, 4, 13))
F = x**2 + 2*y**2 + 3*z**2
need("T2 normal (2,4,6) -> x+2y+3z=6", [diff(F, v_).subs({x: 1, y: 1, z: 1}) for v_ in (x, y, z)] == [2, 4, 6] and 1 + 2 + 3 == 6)
f = x**2*y - 3*y
gr = Matrix([diff(f, x), diff(f, y)]).subs({x: 2, y: 1})
need("G1 grad (4,1), D_u = 16/5, max rate sqrt17", gr == Matrix([4, 1]) and gr.dot(Matrix([3, 4])/5) == Rational(16, 5) and gr.norm() == sqrt(17))
zz = (x**2 + x*y).subs({x: s*t, y: s + t})
need("G2 dz/ds at (1,2) = 16", diff(zz, s).subs({s: 1, t: 2}) == 16)
f = x**3 - 3*x + y**2 + 6*y
crit = solve([diff(f, x), diff(f, y)], [x, y], dict=True)
need("C1 critical points (1,-3), (-1,-3)", {(c[x], c[y]) for c in crit} == {(1, -3), (-1, -3)})
D = lambda p: (diff(f, x, 2)*diff(f, y, 2) - diff(f, x, y)**2).subs({x: p[0], y: p[1]})
need("C1 (1,-3) min, (-1,-3) saddle", D((1, -3)) == 12 and diff(f, x, 2).subs(x, 1) > 0 and D((-1, -3)) == -12)
# ---- Exam 1: vectors and geometry
P, Q, R = Matrix([1, 0, 2]), Matrix([2, 1, 0]), Matrix([0, 3, 1])
n = (Q - P).cross(R - P)
need("V1 normal (5,3,4), plane 5x+3y+4z=13", n == Matrix([5, 3, 4]) and all(n.dot(p) == 13 for p in (P, Q, R)))
need("V1 triangle area 5*sqrt2/2", simplify(n.norm()/2 - 5*sqrt(2)/2) == 0)
pt = Matrix([1, 2, 3]) + t*Matrix([2, -1, 1])
tv = solve(sum(pt) - 12, t)[0]
need("V2 intersection t=3 at (7,-1,6)", tv == 3 and pt.subs(t, 3) == Matrix([7, -1, 6]))
L1 = Matrix([1, 0, 0]) + t*Matrix([1, 1, 1]); L2 = Matrix([0, 1, 2]) + s*Matrix([2, 1, 0])
need("V3 skew: not parallel, no intersection",
     Matrix([1, 1, 1]).cross(Matrix([2, 1, 0])) != zeros(3, 1) and solve(list(L1 - L2), [t, s], dict=True) == [])
tp = symbols('tp', positive=True)  # t > 0 on [1, e]
rr = Matrix([2*tp, tp**2, log(tp)])
speed = simplify(rr.diff(tp).norm())
# both sides positive for t > 0, so equal squares means equal speeds
need("V4 speed 2t + 1/t", simplify(speed**2 - (2*tp + 1/tp)**2) == 0)
need("V4 arc length e^2", simplify(integrate(2*tp + 1/tp, (tp, 1, E)) - E**2) == 0)
c = Matrix([2*cos(t), 2*sin(t), 2*cos(t) + 2*sin(t)])
need("V5 on both surfaces", simplify(c[0]**2 + c[1]**2 - 4) == 0 and simplify(c[2] - c[0] - c[1]) == 0)
rr = Matrix([t**2, t**3, t])
need("V6 tangent line point (1,1,1), direction (2,3,1)", rr.subs(t, 1) == Matrix([1, 1, 1]) and rr.diff(t).subs(t, 1) == Matrix([2, 3, 1]))
rr = Matrix([3*cos(t), 3*sin(t), 4*t])
need("V7 unit tangent (-3sin t, 3cos t, 4)/5", simplify(rr.diff(t)/rr.diff(t).norm() - Matrix([-3*sin(t), 3*cos(t), 4])/5) == zeros(3, 1))
# ---- Exam 3: integrals
need("I1 reversed order = (e-1)/2", integrate(integrate(exp(y**2), (x, 0, y)), (y, 0, 1)) == (E - 1)/2)
need("I2 polar = pi(1 - e^-4)", simplify(integrate(integrate(exp(-r**2)*r, (r, 0, 2)), (th, 0, 2*pi)) - pi*(1 - exp(-4))) == 0)
need("I3 surface area = pi/6 (5sqrt5 - 1)", simplify(integrate(integrate(sqrt(1 + 4*r**2)*r, (r, 0, 1)), (th, 0, 2*pi)) - pi/6*(5*sqrt(5) - 1)) == 0)
need("I4 cylindrical volume = 8pi", integrate(integrate((4 - r**2)*r, (r, 0, 2)), (th, 0, 2*pi)) == 8*pi)
need("I5 spherical = 18pi(1 - sqrt2/2)", simplify(integrate(integrate(integrate(rho**2*sin(ph), (rho, 0, 3)), (ph, 0, pi/4)), (th, 0, 2*pi)) - 18*pi*(1 - sqrt(2)/2)) == 0)
need("I6 type I region = 4/3", integrate(integrate(1, (y, x**2, 2*x)), (x, 0, 2)) == Rational(4, 3))
print("ALL OK" if ok else "SOME FAILED")
raise SystemExit(0 if ok else 1)

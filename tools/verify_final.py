#!/usr/bin/env python3
"""Checks every answer and key intermediate step in the Final Tutor app (pip install sympy).
Run: python3 tools/verify_final.py   (exits non-zero on any failure)
"""
from sympy import *
x, t = symbols('x t', real=True)
C, C1, C2, C3, K = symbols('C C1 C2 C3 K')
ok = True


def need(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok &= bool(cond)


def zero(e):
    return simplify(e) == 0


def ode(name, residual):
    need(name, zero(residual))


def system(name, A, X, F=None):
    F = F if F is not None else zeros(A.rows, 1)
    need(name, simplify(diff(X, t) - A * X - F) == zeros(A.rows, 1))


def implicit(name, Fxy, yfun, rhs):
    """F(x, y) = C defines y; check dy/dx = -F_x/F_y equals rhs(x, y)."""
    Y = symbols('Y')
    F = Fxy.subs(yfun, Y)
    need(name, zero(-diff(F, x) / diff(F, Y) - rhs(Y)))


y = Function('y')(x)
Y = symbols('Y')

# ---------- Exam 1 material
s = (C - 6 * x**3)**Rational(-1, 3)
ode("separable y' = 6x^2 y^4", diff(s, x) - 6 * x**2 * s**4)
s = tan(3 * x**2 + pi / 3)
ode("separable IVP", diff(s, x) - 6 * x * (1 + s**2)); need("separable IVP y(0)", s.subs(x, 0) == sqrt(3))
s = 3 + C * exp(-2 * x)
ode("linear y' + 2y = 6", diff(s, x) + 2 * s - 6)
s = ((Rational(2, 5)) * cos(x) + C / cos(x)**4)**Rational(-1, 2)
ode("Exam1 Q4 Bernoulli", diff(s, x) + 2 * tan(x) * s - sin(x) * s**3)
u = Rational(2, 5) * cos(x) + C / cos(x)**4
ode("Exam1 Q4 u equation", diff(u, x) - 4 * tan(x) * u + 2 * sin(x))
s = (x**2 + C * x**6)**Rational(-1, 2)
ode("Bernoulli practice", diff(s, x) + 3 / x * s - 2 * x * s**3)
# exact
Fxy = x**2 * Y + exp(x) + Y**3 - 4 * Y
need("exact M_y = N_x", diff(2 * x * Y + exp(x), Y) == diff(x**2 + 3 * Y**2 - 4, x))
need("exact potential", diff(Fxy, x) == 2 * x * Y + exp(x) and diff(Fxy, Y) == x**2 + 3 * Y**2 - 4)
# homogeneous Exam1 Q3
Fh = atan(Y / x) + log(1 + (Y / x)**2) - log(x)
need("Exam1 Q3 homogeneous", zero(-diff(Fh, x) / diff(Fh, Y) - (x**2 + x * Y + 3 * Y**2) / (x**2 + 2 * x * Y)))
s = sqrt(2) * x * tan(sqrt(2) * log(x) + C)
ode("homogeneous practice", diff(s, x) - (2 * x**2 + x * s + s**2) / x**2)
# reduction of order Exam1 Q2
s = (C1 + C2 * exp(4 * x))**Rational(1, 4)
ode("Exam1 Q2 reduction", s * diff(s, x, 2) + 3 * diff(s, x)**2 - 4 * s * diff(s, x))
# piecewise Exam1 Q1 (x < c branch)
c = symbols('c')
s = -(x - c)**2
need("Exam1 Q1 left branch", zero((diff(s, x) - 2 * (c - x)).subs(x, c - 1)) and zero(diff(s, x) - 2 * (c - x)))

# ---------- Exam 2 material
xe = symbols('xe')
E = exp(xe)
f = lambda v: -v * (v - 1)**2 * (v - 2) * (v - 4)**2
signs = [sign(f(v)) for v in (-1, Rational(1, 2), Rational(3, 2), 3, 5)]
need("Exam2 Q1 signs - + + - -", signs == [-1, 1, 1, -1, -1])
yy = 2; xx = 0; h = Rational(1, 4); seq = []
for _ in range(3):
    yy = yy + h * 2 * (xx + yy); xx += h; seq.append(yy)
need("Exam2 Q2 Euler 3, 37/8, 115/16", seq == [3, Rational(37, 8), Rational(115, 16)])
r = symbols('r')
need("Exam2 Q3 expansion", expand(r * (r**2 + 4)**3) == r**7 + 12 * r**5 + 48 * r**3 + 64 * r)
s = (1 + x**2) * sin(2 * x) + 1
ode("Exam2 Q3 satisfies ODE", diff(s, x, 7) + 12 * diff(s, x, 5) + 48 * diff(s, x, 3) + 64 * diff(s, x))
s = C1 * exp(x) + exp(2 * x) * (C2 * cos(x) + C3 * sin(x))
ode("Exam2 Q4", diff(s, x, 3) - 5 * diff(s, x, 2) + 9 * diff(s, x) - 5 * s)
need("Wronskian e^2x, e^3x", zero(exp(2*x)*diff(exp(3*x), x) - diff(exp(2*x), x)*exp(3*x) - exp(5*x)))

# ---------- Exam 3 material
s = exp(-2 * x) * (C1 + C2 * x + x**3 + x**2)
ode("Exam3 Q4 UC", diff(s, x, 2) + 4 * diff(s, x) + 4 * s - (6 * x + 2) * exp(-2 * x))
s = C1 * cos(2 * x) + C2 * sin(2 * x) + x * sin(2 * x)
ode("trig resonance", diff(s, x, 2) + 4 * s - 4 * cos(2 * x))
s = exp(-x) * (C1 * cos(sqrt(2) * x) + C2 * sin(sqrt(2) * x)) + Rational(5, 2) * (cos(x) + sin(x))
ode("trig practice", diff(s, x, 2) + 2 * diff(s, x) + 3 * s - 10 * cos(x))
system("elimination homogeneous", Matrix([[1, 2], [2, 1]]),
       Matrix([C1 * exp(3*t) + C2 * exp(-t), C1 * exp(3*t) - C2 * exp(-t)]))
system("elimination nonhomogeneous", Matrix([[2, 1], [1, 2]]),
       Matrix([C1*exp(3*t) + C2*exp(t) - 2*t + 1, C1*exp(3*t) - C2*exp(t) + t]), Matrix([3*t - 4, 0]))
xs = C1*exp(3*t) + C2*exp(t) - 2*t + 1
need("elimination reduced ODE", zero(diff(xs, t, 2) - 4*diff(xs, t) + 3*xs - (-6*t + 11)))
system("2x2 real", Matrix([[4, 2], [1, 3]]), C1*exp(5*t)*Matrix([2, 1]) + C2*exp(2*t)*Matrix([1, -1]))
system("3x3 real", Matrix([[1, 1, 0], [0, 2, 1], [0, 0, 3]]),
       C1*exp(t)*Matrix([1, 0, 0]) + C2*exp(2*t)*Matrix([1, 1, 0]) + C3*exp(3*t)*Matrix([1, 2, 2]))
A = Matrix([[1, 0, -2], [0, 3, 0], [2, 0, 1]])
need("Exam3 Q3 char poly", factor((A - r*eye(3)).det()) == factor((3 - r)*((1 - r)**2 + 4)))
need("Exam3 Q3 eigvec", simplify((A - (1 + 2*I)*eye(3)) * Matrix([1, 0, -I])) == zeros(3, 1))
system("Exam3 Q3 solution", A, C1*exp(3*t)*Matrix([0, 1, 0]) + C2*exp(t)*Matrix([cos(2*t), 0, sin(2*t)])
       + C3*exp(t)*Matrix([sin(2*t), 0, -cos(2*t)]))
A = Matrix([[1, -4], [1, 5]])
need("Exam3 Q2 generalized", (A - 3*eye(2))*Matrix([1, 0]) == Matrix([-2, 1]))
system("Exam3 Q2 solution", A, C1*exp(3*t)*Matrix([-2, 1]) + C2*exp(3*t)*Matrix([1 - 2*t, t]))
for name, A, lam, v1, v2, sol2 in [
    ("HW 5.6 #1", Matrix([[-2, 1], [-1, -4]]), -3, Matrix([1, -1]), Matrix([1, 0]), Matrix([t + 1, -t])),
    ("HW 5.6 #2", Matrix([[3, -1], [1, 1]]), 2, Matrix([1, 1]), Matrix([1, 0]), Matrix([t + 1, t])),
    ("HW 5.6 #3", Matrix([[1, -2], [2, 5]]), 3, Matrix([1, -1]), Matrix([0, Rational(-1, 2)]),
     Matrix([t, -t - Rational(1, 2)])),
]:
    need(name + " repeated", factor((A - r*eye(2)).det()) == (r - lam)**2)
    need(name + " v1", A*v1 == lam*v1)
    need(name + " v2", (A - lam*eye(2))*v2 == v1)
    system(name + " solution", A, C1*exp(lam*t)*v1 + C2*exp(lam*t)*sol2)

# ---------- applications and formulas
P0, Kc, rr, k, Ta, T0 = symbols('P0 K r k T_a T_0', positive=True)
P = Kc / (1 + (Kc - P0) / P0 * exp(-rr*t))
ode("logistic solution", diff(P, t) - rr*P*(1 - P/Kc)); need("logistic P(0)", zero(P.subs(t, 0) - P0))
T = Ta + (T0 - Ta)*exp(-k*t)
ode("cooling solution", diff(T, t) + k*(T - Ta))
a, b, uu = symbols('a b u', positive=True)
need("atan formula", zero(diff(atan(uu/a)/a, uu) - 1/(a**2 + uu**2)))
need("asin formula", zero(diff(asin(uu/a), uu) - 1/sqrt(a**2 - uu**2)))
need("partial fractions", zero(1/((uu - a)*(uu - b)) - (1/(uu - a) - 1/(uu - b))/(a - b)))
need("tan integral", zero(diff(-log(cos(x)), x) - tan(x)))
need("cot integral", zero(diff(log(sin(x)), x) - cot(x)))
need("ln(1+u^2)", zero(diff(log(1 + uu**2), uu) - 2*uu/(1 + uu**2)))

# ---------- new retest problems
s = sqrt(C*x**3 - x**2)
ode("R1 homogeneous", diff(s, x) - (x**2 + 3*s**2)/(2*x*s))
s = sqrt(C1*x + C2)
ode("R2 reduction (x missing)", s*diff(s, x, 2) + diff(s, x)**2)
A = Matrix([[2, 0, 0], [0, 0, 1], [0, -4, 0]])
need("R3 eigvec", simplify((A - 2*I*eye(3))*Matrix([0, 1, 2*I])) == zeros(3, 1))
system("R3 solution", A, C1*exp(2*t)*Matrix([1, 0, 0]) + C2*Matrix([0, cos(2*t), -2*sin(2*t)])
       + C3*Matrix([0, sin(2*t), 2*cos(2*t)]))
s = C1*exp(2*x) + C2*exp(-x) + cos(x) - 3*sin(x)
ode("R4 trig UC", diff(s, x, 2) - diff(s, x) - 2*s - 10*sin(x))
s = x*exp(-x) + 5
ode("R5 reverse characteristic", diff(s, x, 3) + 2*diff(s, x, 2) + diff(s, x))
need("R5 polynomial", expand(r*(r + 1)**2) == r**3 + 2*r**2 + r)
s = exp(-x)/(C - x)
ode("R6 Bernoulli", diff(s, x) + s - exp(x)*s**2)
s = C1*cos(x) + C2*sin(x) + cos(x)*log(cos(x)) + x*sin(x)
ode("R7 variation of parameters", diff(s, x, 2) + s - 1/cos(x))
# method-ID drill: exactness of item d
need("drill exact", diff(3*x**2 + Y*cos(x), Y) == diff(sin(x) - 4*Y**3, x))

print("ALL OK" if ok else "SOME FAILED")
raise SystemExit(0 if ok else 1)

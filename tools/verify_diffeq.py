#!/usr/bin/env python3
"""Checks every answer and intermediate step shown in the DiffEq Tutor app (pip install sympy).
Run: python3 tools/verify_diffeq.py   (exits non-zero on any failure)
"""
from sympy import *
x,t=symbols('x t'); C1,C2,C3=symbols('C1 C2 C3')
ok=True
def need(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ")+name); ok &= bool(cond)
def ode(name, L, sol):
    need(name, simplify(L(sol))==0)
def system(name, A, F, X):
    need(name, simplify(diff(X,t)-A*X-F)==zeros(A.rows,1))
def indep(name, vecs):
    M=Matrix.hstack(*[v.subs(t,0) for v in vecs]); need(name+" independent", M.det()!=0)

# Q8 real solutions
A=Matrix([[3,0,0],[0,1,-2],[0,2,1]]); a=Matrix([0,0,1]); b=Matrix([0,1,0])
X1=exp(t)*(a*cos(2*t)-b*sin(2*t)); X2=exp(t)*(a*sin(2*t)+b*cos(2*t)); X0=exp(3*t)*Matrix([1,0,0])
for n,X in [("Q8 X0",X0),("Q8 X1",X1),("Q8 X2",X2)]: system(n,A,zeros(3,1),X)
indep("Q8",[X0,X1,X2])
# Q7 eigvec (1,2,2)
A=Matrix([[1,1,0],[0,2,1],[0,0,3]]); need("Q7 v3", A*Matrix([1,2,2])==3*Matrix([1,2,2]))

# P1 independent complex 2x2: A=[[1,-5],[1,-3]]
A=Matrix([[1,-5],[1,-3]]); print("P1 eig", A.eigenvals())
lam=-1+I; v=Matrix([2+I,1]); need("P1 eigvec", simplify(A*v-lam*v)==zeros(2,1))
a=Matrix([2,1]); b=Matrix([1,0])
X1=exp(-t)*(a*cos(t)-b*sin(t)); X2=exp(-t)*(a*sin(t)+b*cos(t))
system("P1 X1",A,zeros(2,1),X1); system("P1 X2",A,zeros(2,1),X2); indep("P1",[X1,X2])

# P2 mixed 3x3: A=[[2,0,0],[0,-1,-3],[0,3,-1]]
A=Matrix([[2,0,0],[0,-1,-3],[0,3,-1]]); print("P2 eig", A.eigenvals())
lam=-1+3*I; v=Matrix([0,I,1]); need("P2 eigvec", simplify(A*v-lam*v)==zeros(3,1))
a=Matrix([0,0,1]); b=Matrix([0,1,0])
X0=exp(2*t)*Matrix([1,0,0]); X1=exp(-t)*(a*cos(3*t)-b*sin(3*t)); X2=exp(-t)*(a*sin(3*t)+b*cos(3*t))
for n,X in [("P2 X0",X0),("P2 X1",X1),("P2 X2",X2)]: system(n,A,zeros(3,1),X)
indep("P2",[X0,X1,X2])

# P3 nontriangular defective: A=[[3,-1],[1,1]]
A=Matrix([[3,-1],[1,1]]); print("P3 eig", A.eigenvals(), "rank(A-2I)", (A-2*eye(2)).rank())
v1=Matrix([1,1]); v2=Matrix([1,0])
need("P3 v1", A*v1==2*v1); need("P3 v2", (A-2*eye(2))*v2==v1)
X1=exp(2*t)*v1; X2=exp(2*t)*(t*v1+v2)
system("P3 X1",A,zeros(2,1),X1); system("P3 X2",A,zeros(2,1),X2); indep("P3",[X1,X2])

# P4 trig resonance: y'' + 9y = 6 sin 3x -> yp = -x cos 3x
ode("P4", lambda s: diff(s,x,2)+9*s-6*sin(3*x), C1*cos(3*x)+C2*sin(3*x)-x*cos(3*x))
# P5 repeated duplication: y'' - 6y' + 9y = (6x+4)e^{3x} -> (x^3+2x^2)e^{3x}
ode("P5", lambda s: diff(s,x,2)-6*diff(s,x)+9*s-(6*x+4)*exp(3*x), exp(3*x)*(C1+C2*x+2*x**2+x**3))
# P6 nonhomogeneous elimination
A=Matrix([[1,2],[2,1]]); F=Matrix([-t-1,-2*t-1])
X=Matrix([C1*exp(3*t)+C2*exp(-t)+t, C1*exp(3*t)-C2*exp(-t)+1]); system("P6",A,F,X)

# Exam set extras
# E1 combined forcing: y'' - y' - 2y = (6x - 1)e^{x}? choose yp=(Ax+B)e^x, roots 2,-1 -> s=0
yp=(-3*x-1)*exp(x); f=simplify(diff(yp,x,2)-diff(yp,x)-2*yp); print("E1 forcing", factor(f))
ode("E1", lambda s: diff(s,x,2)-diff(s,x)-2*s-f, C1*exp(2*x)+C2*exp(-x)+yp)
# E5 homogeneous elimination: x' = 4x - y, y' = 2x + y  (eig 2,3)
A=Matrix([[4,-1],[2,1]]); print("E5 eig", A.eigenvects())
X=Matrix([C1*exp(2*t)+C2*exp(3*t), 2*C1*exp(2*t)+C2*exp(3*t)]); system("E5",A,zeros(2,1),X)
# E7 3x3 distinct: A=[[2,0,0],[1,3,0],[0,1,-1]]  lower triangular
A=Matrix([[2,0,0],[1,3,0],[0,1,-1]]); print("E7", A.eigenvects())
# E9 triangular defective lower: A=[[-2,0],[1,-2]]
A=Matrix([[-2,0],[1,-2]]); v1=Matrix([0,1]); v2=Matrix([1,0])
need("E9 v1",A*v1==-2*v1); need("E9 v2",(A+2*eye(2))*v2==v1)
system("E9",A,zeros(2,1),C1*exp(-2*t)*v1+C2*exp(-2*t)*(t*v1+v2))

# ---- review Q1-Q6 answers and intermediate lines shown on screen
ode("Q1", lambda s: diff(s,x,2)-3*diff(s,x)+2*s-(2*x+5)*exp(3*x), C1*exp(x)+C2*exp(2*x)+(x+1)*exp(3*x))
ode("Q2", lambda s: diff(s,x,2)+4*s-4*cos(2*x), C1*cos(2*x)+C2*sin(2*x)+x*sin(2*x))
ode("Q3", lambda s: diff(s,x,2)+4*diff(s,x)+4*s-(6*x+2)*exp(-2*x), exp(-2*x)*(C1+C2*x+x**2+x**3))
system("Q5", Matrix([[1,2],[2,1]]), zeros(2,1), Matrix([C1*exp(3*t)+C2*exp(-t), C1*exp(3*t)-C2*exp(-t)]))
system("Q6", Matrix([[2,1],[1,2]]), Matrix([3*t-4,0]),
       Matrix([C1*exp(3*t)+C2*exp(t)-2*t+1, C1*exp(3*t)-C2*exp(t)+t]))
xs=C1*exp(3*t)+C2*exp(t)-2*t+1
need("Q6 reduced ODE", simplify(diff(xs,t,2)-4*diff(xs,t)+3*xs-(-6*t+11))==0)
xs=C1*exp(3*t)+C2*exp(-t)
need("Q5 reduced ODE", simplify(diff(xs,t,2)-2*diff(xs,t)-3*xs)==0)
xs=C1*exp(3*t)+C2*exp(-t)+t
need("P6 reduced ODE", simplify(diff(xs,t,2)-2*diff(xs,t)-3*xs-(-3*t-2))==0)
need("P6 y formula", simplify((diff(xs,t)-xs+t+1)/2-(C1*exp(3*t)-C2*exp(-t)+1))==0)
xs=C1*exp(2*t)+C2*exp(3*t)
need("E5 reduced ODE", simplify(diff(xs,t,2)-5*diff(xs,t)+6*xs)==0)
need("E5 y = 4x - x'", simplify(4*xs-diff(xs,t)-(2*C1*exp(2*t)+C2*exp(3*t)))==0)
# Q1 coefficient equations: 2A = 2, 3A + 2B = 5
A_,B_=symbols('A B'); yp=(A_*x+B_)*exp(3*x)
r=expand(simplify((diff(yp,x,2)-3*diff(yp,x)+2*yp)/exp(3*x)))
need("Q1 matching", r==expand(2*A_*x+3*A_+2*B_))
yp=(A_*x+B_)*exp(x); r=expand(simplify((diff(yp,x,2)-diff(yp,x)-2*yp)/exp(x)))
need("E1 matching", r==expand(-2*A_*x+A_-2*B_))
# displayed complex solution vectors
need("P1 X1 shown", simplify(exp(-t)*Matrix([2*cos(t)-sin(t), cos(t)])-exp(-t)*(Matrix([2,1])*cos(t)-Matrix([1,0])*sin(t)))==zeros(2,1))
need("P1 X2 shown", simplify(exp(-t)*Matrix([2*sin(t)+cos(t), sin(t)])-exp(-t)*(Matrix([2,1])*sin(t)+Matrix([1,0])*cos(t)))==zeros(2,1))
# Q9, Q10 shown forms
A=Matrix([[3,1],[0,3]]); system("Q9", A, zeros(2,1), C1*exp(3*t)*Matrix([1,0])+C2*exp(3*t)*Matrix([t,1]))
A=Matrix([[1,-4],[1,5]]); system("Q10", A, zeros(2,1), C1*exp(3*t)*Matrix([-2,1])+C2*exp(3*t)*Matrix([1-2*t,t]))
A=Matrix([[3,-1],[1,1]]); system("P3 shown", A, zeros(2,1), C2*exp(2*t)*Matrix([t+1,t]))
A=Matrix([[2,0,0],[1,3,0],[0,1,-1]])
system("E7", A, zeros(3,1), C1*exp(2*t)*Matrix([-3,3,1])+C2*exp(3*t)*Matrix([0,4,1])+C3*exp(-t)*Matrix([0,0,1]))
A=Matrix([[-2,0],[1,-2]]); system("E9 shown", A, zeros(2,1), C2*exp(-2*t)*Matrix([1,t]))
# 2x2 shortcut and derivative identities
a,b,c,d,lam,r_,k=symbols('a b c d lambda r k')
M=Matrix([[a,b],[c,d]]); v=Matrix([b,lam-a])
res=(M-lam*eye(2))*v; need("tr_22 row 1", simplify(res[0])==0)
need("pre_diff 1", simplify(diff(x*exp(r_*x),x)-(1+r_*x)*exp(r_*x))==0)
need("pre_diff 2", simplify(diff(x**2*exp(r_*x),x,2)-(2+4*r_*x+r_**2*x**2)*exp(r_*x))==0)
need("pre_diff 3", simplify(diff(x*cos(k*x),x,2)-(-2*k*sin(k*x)-k**2*x*cos(k*x)))==0)
need("pre_diff 4", simplify(diff(x*sin(k*x),x,2)-(2*k*cos(k*x)-k**2*x*sin(k*x)))==0)

print("ALL OK" if ok else "SOME FAILED")
raise SystemExit(0 if ok else 1)

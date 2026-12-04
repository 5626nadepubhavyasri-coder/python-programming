import sympy as sp

x, y, c = sp.symbols('x y c')

M = sp.sympify(input("Enter M(x,y): "),
               locals={'x': x, 'y': y})
N = sp.sympify(input("Enter N(x,y): "),
               locals={'x': x, 'y': y})

dM_dy = sp.diff(M, y)
dN_dx = sp.diff(N, x)

print("dM/dy =", dM_dy)
print("dN/dx =", dN_dx)

if sp.simplify(dM_dy - dN_dx) == 0:
    print("The equation is exact")

    F = sp.integrate(M, x)
    G = sp.integrate(N - sp.diff(F, y), y)

    sp.pprint(sp.Eq(F + G, c))
else:
    print("The equation is not exact")

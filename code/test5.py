import sympy as sp

x = sp.symbols('x')
y = sp.Function('y')(x)

eq = sp.Eq(y.diff(x,2) - y,2*x**2 - x - 3)
result = sp.dsolve(eq,y)
print(result.rhs)

x = sp.symbols('x')
y = sp.Function('y')(x)
eq2 = sp.Eq(y.diff(x,2) + 3*y.diff(x,1) - 10*y,-sp.cos(x) + 16 * sp.exp(3*x))
result2 = sp.dsolve(eq2)
print(result2.rhs)

x = sp.symbols('x')
y = sp.Function('y')(x)
eq3 = sp.Eq(y.diff(x,2) - 6*y.diff(x,1) + 9*y,1/x)
result3 = sp.dsolve(eq3)
print(result3.rhs)
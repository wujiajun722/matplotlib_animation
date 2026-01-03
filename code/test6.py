# import sympy as sp

# x, y, z, t = sp.symbols("x,y,z,t")

# T,X,u = map(sp.Function,'TXu')
# # u = sp.Function('u')
# # X = sp.Function('X')
# # T = sp.Function('T')

# eq = sp.Eq( u(x, t).diff(x), u(x, t).diff(t)*sp.exp( u(x, t) ) )
# print("偏微分方程")
# print(eq)

# #分离变量
# res = sp.pde_separate_add(eq, u(x, t), [X(x), T(t)])

# #分离变量的结果
# for re in res:
#     print(re)
#     pass
# k = sp.symbols("k")
# eq1 = sp.Eq(res[0],k)
# print(eq1)
# sol1 = sp.dsolve(res[0]-k,X(x))
# print(sol1.rhs)

# eq2 = sp.Eq(res[1],k)
# print(eq2)
# sol2 = sp.dsolve(res[1]-k,T(t))
# print(sol2.rhs)
# eq3 = sp.Eq( u(x, t),sol1.rhs * sol2.rhs )
# print(eq3)

# expr = eq.subs({ u(x, t):eq3.rhs}).subs({k:1,x:1,t:1,list(eq3.rhs.free_symbols)[0]:1}).evalf()

# expr = sp.simplify(expr)
# print(expr)

# 采用分离变量法解一些微分方程
# import sympy as sp
# x = sp.symbols('x')
# y = sp.Function('y')(x)
# eq = sp.Eq(y.diff(x,1),y**2)
# result = sp.dsolve(eq,y)
# print(result.rhs)
# eq2 = sp.Eq(y,result.rhs)
# print(eq2)
# ics = {y.subs(x,0):1}
# result2 = sp.dsolve(eq,y,ics=ics)
# print(result2)
# print('########################################')
# 采用分离变量法解一些偏微分方程
import sympy as sp
x = sp.symbols('x',real = True)
t = sp.symbols('t',real = True)
a = sp.symbols('a',real = True)
a = 1
n = sp.symbols('n',integer = True)
l = 1
n = 1
# T,X,u = map(sp.Function,'TXu')
u = sp.Function('u',real = True)(x,t)
X = sp.Function('X',real = True)(x)
T = sp.Function('T',real = True)(t)

eq = sp.Eq( u.diff(t,2), a**2*u.diff(x,2))
res = sp.pde_separate_add(eq, u, [X, T])
#分离变量的结果
for re in res:
    # print(re)
    pass
k = sp.Function('k')(l,n)
k = n**2 * sp.pi**2/l**2
# eq1 = sp.Eq(res[0],-k*X)
# # print(eq1)
# sol1 = sp.dsolve(res[0]+k*X,X)
# # print(sol1.rhs)
# eqX = sp.Eq(X,sol1.rhs)
# print(eqX)
# ics = {X.subs(x,0):0,X.subs(x,1):0}
# sol2 = sp.dsolve(res[0]+k*X,X,ics=ics)
# print(sol2)

eq1 = sp.Eq(res[0],-k*X)
# print(eq1)
sol1 = sp.dsolve(eq1,X)
# eqX = sp.Eq(X,sol1.rhs)
# print(eqX)
icsX = {X.subs(x,0):0,X.subs(x,l):0}
resultX = sp.dsolve(eq1,X,ics=icsX)


eq2 = sp.Eq(res[1],-k*T)
# print(eq2)
sol2 = sp.dsolve(eq2,T)
icsT = {T.subs(t,0):sp.sin(x),T.diff(t).subs(t,0):sp.cos(x)}
resultT = sp.expand_complex(sp.dsolve(eq2,T,ics=icsT))

eq3 = sp.Eq(u , resultX.rhs * resultT.rhs)
print(eq3)




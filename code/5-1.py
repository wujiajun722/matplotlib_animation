import sympy as sp
import matplotlib.pyplot as plt
import os
# 一元一次方程
x = sp.symbols('x')
# 假定待解方程为：x+3=0
equation = sp.Eq(x + 3,0)
result1 = sp.solve(equation,x)
print(result1)
# 结果是[-3]
###########################################
# 二元一次方程组
x,y = sp.symbols('x y')
# 假定方程组为x+y=3,x-3y=10
equation1 = sp.Eq(x+y,3)
equation2 = sp.Eq(4*x+y,12)
result2 = sp.solve((equation1,equation2),(x,y))
print(result2)
# 结果是{x: 3, y: 0}
###########################################
# 一元二次方程
x = sp.symbols('x')
# 假定方程为x^2+3x-4=0
equation3 = sp.Eq(x**2+3*x-4,0)
result3 = sp.solve(equation3,x)
print(result3)
# 结果是[-4, 1]，表示有两个解，一个是-4，另一个是1
###########################################
# 一阶微分方程
x = sp.symbols('x')
y = sp.Function('y')(x)
# 假定方程为dy/dx+y+x=0
equation4 = sp.Eq(y.diff(x) + y + x,0)
result4 = sp.dsolve(equation4,y)
print("通解为：" + str(result4))
# 结果是“通解为：Eq(y(x), C1*exp(-x) - x + 1)”表示通解：y(x)=C1*exp(-x) - x + 1)
# 如果提供初始条件：f(0) = 3，可以求出特解
initial_condition = {y.subs(x,0):3}
result_with_condi = sp.dsolve(equation4,y,ics=initial_condition)
print("特解为：" + str(result_with_condi))
# 结果为：特解为：Eq(y(x), -x + 1 + 2*exp(-x))
###########################################
# 二阶微分方程
x = sp.symbols('x')
y = sp.Function('y')(x)
# 假定方程为d2y/dx2-10=0
equation5 = sp.Eq(y.diff(x,2) - 10,0)
result5 = sp.dsolve(equation5,y)
print("通解为：" + str(result5))
# 结果是Eq(y(x), C1 + C2*x + 5*x**2)表示通解：y(x)=C1 + C2*x + 5*x**2)
# 如果提供初始条件：f(0) = 3，f'(0) = 5可以求出特解
initial_condition = {y.subs(x,0):3 , y.diff(x).subs(x,0):5}
result_with_condi2 = sp.dsolve(equation5,y,ics=initial_condition)
print("特解为：" + str(result_with_condi2))
# 结果为：“特解为：Eq(y(x), 5*x**2 + 5*x + 3)”，表示y(x)=5*x**2 + 5*x + 3
###########################################
# 一阶偏微分方程
x,y = sp.symbols('x y')
u = sp.Function('u')(x,y)
# 二阶微分方程的表达式为uxx=auyy
alpha = sp.symbols('alpha')
equation6 = sp.Eq(u.diff(x) - alpha * u.diff(y) , sp.sin(x))
# 求出这个二阶偏微分方程的通解
result6 = sp.pdsolve(equation6).subs(alpha,2)
print("通解为:" + str(result6))
# 这个例子里，结果是Eq(u(x, y), F(x - y))，表示u(x,y) = F(-ax-y)
###########################################
# 说明一下，关于python有没有什么好的办法，可以解带边界条件的偏微分方程(pde)，我是没有找到比较合适的方法。
# 查询一些资料，网上是说python可以用FEnics，后续会查相关资料写相关FEnics的文档。
###########################################
# 不定积分
x = sp.symbols('x')
# 定积分函数
f = 2*x**2 + 3*x + sp.sin(x)
result7 = sp.integrate(f,x)
print("不定积分为：" + str(result7))
###########################################
# 定积分
x = sp.symbols('x')
# 定积分函数
f = 2*x**2 + 3*x + sp.sin(x)
result8 = sp.integrate(f,(x,0,sp.pi))
print("定积分为：" + str(result8))
# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题
fig , ax = plt.subplots()
ax.set_xlim(0,3)
ax.set_ylim(0,4.5)
ax.text(1,0,'一元一次方程：' + str(result1))
ax.text(1,0.5,'二元一次方程组：' + str(result2))
ax.text(1,1,'一元二次方程：' + str(result3))
ax.text(1,1.7,r'$\frac{dy}{dx} +y+x=0$' + '通解为：' + f'${sp.latex(result4.rhs)}$')
ax.text(1,1.5,r'$\frac{dy}{dx} +y+x=0$' + '特解为：' + f'${sp.latex(result_with_condi.rhs)}$')
ax.text(1,2.7,r'$\frac{d^2y}{dx^2} -10=0$' + '通解为：' + f'${sp.latex(result5.rhs)}$')
ax.text(1,2.2,r'$\frac{d^2y}{dx^2} -10=0$' + '特解为：' + f'${sp.latex(result_with_condi2.rhs)}$')
ax.text(1,3.2,'偏微分方程通解为：' + f'${sp.latex(result6.rhs)}$')
ax.text(1,3.6,'不定积分为：' + r'$\int 2x^2 + 3x + sin(x) = $' + f'${sp.latex(result7)}$')
ax.text(1,4.1,'定积分为：' + r'$\int_{0}^{\pi } 2x^2 + 3x + sin(x) = $' + f'${sp.latex(result8)}$')

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig(r"../figures/" + script_name)
plt.show()
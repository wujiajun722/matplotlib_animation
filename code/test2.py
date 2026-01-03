import sympy as sp
import numpy as np
 
# 定义一个符号变量
x = sp.symbols('x')
 
# 定义一个符号表达式
expr = sp.sin(x) + sp.cos(x)
 
# 使用SymPy进行符号求导
derivative = sp.diff(expr, x)
print("Symbolic derivative:", derivative)
 
# 数值评估：首先将表达式转换为lambda函数，然后用NumPy生成一个数组进行评估
f = sp.lambdify(x, expr, 'numpy')  # 将SymPy表达式转换为NumPy兼容的函数
values = np.linspace(0, 2 * np.pi, 100)  # 创建一个从0到2π的100个点的数组
result = f(values)  # 使用NumPy数组评估表达式
print("Numerical evaluation:", result)
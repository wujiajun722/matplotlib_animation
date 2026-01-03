import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
import os

# 二阶微分方程
t = sp.symbols('t')
x = sp.Function('x')(t)
m,G = sp.symbols('m G')
# 表达式：G=ma
equation = sp.Eq(G,m * x.diff(t,2))

result = sp.dsolve(equation)
print(result)
result2 = result.subs({m:1,G:10})

# print(result2)
# 提供初始条件x(0) = 0,x'(0)=0
ics = {x.subs(t,0):0,x.diff(t).subs(t,0):0}
result_x = sp.dsolve(equation,x,ics=ics).subs({m:1,G:10}).rhs
print(result_x)
result_v = sp.diff(result_x)
print(result_v)

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


t_ = np.arange(0,4,0.01)
f_x = sp.lambdify(t,result_x,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
f_v = sp.lambdify(t,result_v,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
x = f_x(t_)
v = f_v(t_)
fig,ax = plt.subplots()
ax.plot(t_,x,'b-',label = '下落高度')
ax.plot(t_,v,'r--',label = '下落速度速度')

ax.set_xlabel('时间t')
ax.set_ylabel('位移x和速度v')

ax.text(1,20,f'$x={sp.latex(result_x)}$')
ax.text(1,25,f'$v={sp.latex(result_v)}$')

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
ax.legend()
ax.grid()
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
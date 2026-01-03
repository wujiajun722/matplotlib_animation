import numpy as np
import matplotlib.pyplot as plt
import os
import sympy as sp

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()
x = np.arange(-8,8,0.01)
# x_points = np.linspace(0,2*np.pi,100)
y = 0.01*x**3 - 0.05*x**2 + 0.03*x + np.sin(x)
plt.plot(x,y)

# 可以用sympy查找某个函数的导函数
# 定义一个符号变量
x_ = sp.symbols('x')
# 定义一个函数，
f = 0.01*x_**3 - 0.05*x_**2 + 0.03*x_ + sp.sin(x_)
# f_prime就是f的导函数
f_prime = sp.diff(f)

x_point = 1
# argmin()方法可以帮忙找到x所有点距离x_point最小值的索引
# print(np.argmin(np.abs(x - x_point)))
y_point = y[np.argmin(np.abs(x - x_point))]

ax.plot(x,y,'g-')
ax.plot(x_point,y_point,'ro')

ax.text(0,3,r"原函数：$0.01x^3 - 0.05x^2 + 0.03x + \sin\left({x}\right)$")
ax.text(0,2,f'导函数：${sp.latex(f_prime)}$')

# # 计算斜率
k = f_prime.subs(x_,x_point)
b = y_point - k * x_point
# # 切线
line = k * x + b
plt.plot(x,line)

ax.set_aspect(1)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)

plt.show()






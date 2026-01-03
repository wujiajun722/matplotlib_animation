import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
import os
from matplotlib.animation import FuncAnimation

# 二阶微分方程
x,t = sp.symbols('x t',real = True) #位置x，时间t都是实数，不存在虚数部分
A,omega1,omega2 = sp.symbols('A omega1 omega2')

equation = 2*A*sp.cos(omega1 * x)*sp.cos(omega2 * t)
result = equation.subs({omega1:sp.pi,A:1 , omega2:0.5*sp.pi})
print(result)

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题
t_ = np.arange(0,3,0.01)
x_ = np.arange(-1,4,0.01)
f_ = sp.lambdify((x,t),result,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
u = f_(x_,0)
# print(u)

fig2,ax = plt.subplots()
line, = ax.plot([],[],lw=2,label = "驻波")
point, = ax.plot([],[],'ro',label = '任意点')
ax.text(1,3.5,f'驻波方程：${sp.latex(result)}$')
def init():
    ax.set_xlim(-1,4)
    ax.set_ylim(-3,4)
    u_1 = f_(1,0)
    point.set_data([1],[u_1])
    line.set_data(x_,u)
    return line,point
    

def update(frame):
    u = f_(x_,frame*0.05)
    line.set_data(x_,u)
    u_1 = f_(1,frame*0.05)
    point.set_data([1],[u_1])
    return line,point
    

ani = FuncAnimation(fig2,update,frames=300,init_func=init,blit = True, interval=20)

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
ax.legend()
ax.grid()

fig2.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()

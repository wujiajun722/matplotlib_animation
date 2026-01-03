import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
import os

# 二阶微分方程
t = sp.symbols('t',real = True) #时间t是一个实数，不存在虚数部分
x = sp.Function('x')(t)

omega,r = sp.symbols('omega r')
# 圆周运动的二阶微分方程表达式： d^2x/dt^2 = -romega^2 cos(omega t) 
equation = sp.Eq(x.diff(t,2),-r*omega**2*sp.cos(omega*t))

result = sp.dsolve(equation)
print(result)
# 圆周运动的角速度pi，半径为10
result2 = result.subs({omega:sp.pi,r:10})

# print(result2)
# 提供初始条件x(0) = 10,x'(0)=0
ics = {x.subs(t,0):10,x.diff(t).subs(t,0):0}
result_x = sp.dsolve(equation,x,ics=ics).subs({omega:sp.pi,r : 10}).rhs
print(result_x)
result_vx = sp.diff(result_x)
print(result_vx)


# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


t_ = np.arange(0,6,0.01)
f_x = sp.lambdify(t,result_x,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
f_v = sp.lambdify(t,result_vx,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
x = f_x(t_)
v = f_v(t_)
fig,ax = plt.subplots()
ax.plot(t_,x,'b-',label = '圆周运动坐标x')
ax.plot(t_,v,'r--',label = '圆周运动x轴上速度')

ax.set_xlabel(r'圆周运动角度$\theta$',x=1)
ax.set_ylabel('位移x和速度v',y=1)

ax.text(0,4,f'$x={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_x))))}$')
ax.text(0,-7,f'$v={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_vx))))}$')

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
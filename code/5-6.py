import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
import os

# 二阶微分方程
t = sp.symbols('t',real = True) #时间t是一个实数，不存在虚数部分
y = sp.Function('y')(t)
omega,r = sp.symbols('omega r')
# 圆周运动的二阶微分方程表达式： d^2y/dt^2 = -romega^2 sin(omega t) 
equation = sp.Eq(y.diff(t,2),-r*omega**2*sp.sin(omega*t))

result = sp.dsolve(equation)
print(result)
# 圆周运动的角速度pi，半径为10
result2 = result.subs({omega:sp.pi,r:10})

# print(result2)
# 提供初始条件y(0) = 0,x'(0)=10pi。
ics = {y.subs(t,0):0,y.diff(t).subs(t,0):10*sp.pi}
result_y = sp.dsolve(equation,y,ics=ics).subs({omega:sp.pi,r : 10}).rhs
print(result_y)
result_vy = sp.diff(result_y)
print(result_vy)


# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


t_ = np.arange(0,6,0.01)
f_y = sp.lambdify(t,result_y,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
f_v = sp.lambdify(t,result_vy,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
y = f_y(t_)
v = f_v(t_)
fig,ax = plt.subplots()
ax.plot(t_,y,'b-',label = '圆周运动坐标y')
ax.plot(t_,v,'r--',label = '圆周运动y轴上速度')

ax.set_xlabel(r'圆周运动角度$\theta$',x=1)
ax.set_ylabel('位移x和速度v',y=1)

ax.text(0,4,f'$x={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_y))))}$')
ax.text(0,-7,f'$v={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_vy))))}$')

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
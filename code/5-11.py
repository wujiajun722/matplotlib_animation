import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
import os

from matplotlib.animation import FuncAnimation

# 二阶微分方程
t = sp.symbols('t',real = True) #时间t是一个实数，不存在虚数部分
x = sp.Function('x')(t)
y = sp.Function('y')(t)
z = sp.Function('z')(t)
omega,r ,fai2= sp.symbols('omega r fai2')
# 圆周运动的二阶微分方程表达式： d^2x/dt^2 = -romega^2 cos(omega t) 
equation = sp.Eq(x.diff(t,2),-r*omega**2*sp.cos(1.5*omega*t))
# 圆周运动的二阶微分方程表达式： d^2y/dt^2 = -romega^2 sin(omega t) 
equation2 = sp.Eq(y.diff(t,2),-r*omega**2*sp.sin(omega*t + fai2))
equation3 = sp.Eq(z.diff(t,2),-r*omega**2*sp.sin(omega*t))

resultx = sp.dsolve(equation)
resulty = sp.dsolve(equation2)
resultz = sp.dsolve(equation3)

print(resultx)
print(resulty)
# 圆周运动的角速度pi，半径为10
result2x = resultx.subs({omega:sp.pi,r:10})
result2y = resulty.subs({omega:sp.pi,r:10})
result2z = resultz.subs({omega:sp.pi,r:10})
# print(result2)
# 提供初始条件x(0) = 10,x'(0)=0。
ics = {x.subs(t,0):10,x.diff(t).subs(t,0):0}
result_x = sp.dsolve(equation,x,ics=ics).subs({omega:sp.pi,r : 10}).rhs
print(result_x)
result_vx = sp.diff(result_x)
print(result_vx)
# 提供初始条件y(0) = 0,x'(0)=10pi，最大振幅为10，静止释放
icsy = {y.subs(t,0):0,y.diff(t).subs(t,0):10*omega}
result_y = sp.dsolve(equation2,y,ics=icsy).subs({omega:sp.pi,r : 10,fai2:0}).rhs
print(result_y)
result_vy = sp.diff(result_y)
print(result_vy)

icsz = {z.subs(t,0):0,z.diff(t).subs(t,0):10*sp.pi}
result_z = sp.dsolve(equation3,z,ics=icsz).subs({omega:sp.pi,r : 10}).rhs
print(result_z)
result_vz = sp.diff(result_z)
print(result_vz)

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题
t_ = np.arange(0,10,0.05)
f_x = sp.lambdify(t,result_x,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
# f_v = sp.lambdify(theta,result_vx,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
x = f_x(t_)
# v = f_v(t_)
f_y = sp.lambdify(t,result_y,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
# f_v = sp.lambdify(theta,result_vy,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
y = f_y(t_)
# v = f_v(t_)
f_z = sp.lambdify(t,result_z,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
# f_v = sp.lambdify(theta,result_vy,'numpy')# 将SymPy表达式转换为NumPy兼容的函数
z = f_z(t_)
# v = f_v(t_)
###########################################
fig,ax = plt.subplots()
ax.plot(t_,x,'b-',label = '圆周运动坐标y')

ax.plot(t_,y,'g--',label = '圆周运动坐标x')

ax.plot(t_,z,'y--',label = '圆周运动坐标x')

ax.set_xlabel(r'圆周运动角度$\theta$',x=1)
ax.set_ylabel('位移x和速度v',y=1)

# ax.text(0,4,f'$x={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_x))))}$')
# # ax.text(0,7,f'$v={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_vx))))}$')
# ax.text(0,-4,f'$y={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_y))))}$')
# # ax.text(0,-7,f'$v={sp.latex(sp.trigsimp(sp.re(sp.expand_complex(result_vy))))}$')
###########################################

fig = plt.figure()
ax = fig.add_subplot(111,projection = '3d')
line, = ax.plot([],[],[],'ro')
line2, = ax.plot(x,y,z,'b-')
def init(): 
    ax.set_xlim([-11,11])
    ax.set_ylim([-11, 11])
    ax.set_zlim([-11, 11])
    # line.set_data([10],[0],[0])
    return line,
    pass

def update(frame):
    line.set_data(x[frame],y[frame])
    line.set_3d_properties(z[frame])
    return line,
    pass

# ax.set_aspect(1)
ani = FuncAnimation(fig,update,frames=200,init_func=init,blit = True, interval=20)

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
ax.set_xlabel('x轴')
ax.set_ylabel('y轴')
ax.set_zlabel('z轴')


# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
ax.legend()
ax.grid()
plt.savefig('../figures/' + script_name)
ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
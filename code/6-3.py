import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

x = np.arange(-5, 5, 0.3)
y = np.arange(-5, 5, 0.3)
eps=1e-1 #防止奇点附近值过大
# 梯度函数
X, Y = np.meshgrid(x, y)
z =  1/((X+2)**2 + Y**2 + eps) - 1/((X-2)**2 + Y**2 + eps)
fig = plt.figure(figsize=(15, 6))
ax = fig.add_subplot(131,projection = '3d')
ax.set_xlim(-5,5)
ax.set_ylim(-5,5)
ax.plot_surface(X,Y,z,cmap = 'viridis')
ax.set_xlabel('X轴')
ax.set_ylabel('Y轴')
ax.set_zlabel('Z轴')
ax.set_title('电势')

x,y = sp.symbols('x y')
u = 1/((x+2)**2 + y**2 + eps) - 1/((x-2)**2 + y**2 + eps)
dz_dx = sp.diff(u,x)
dz_dy = sp.diff(u,y)
f_dz_dx = sp.lambdify((x,y),dz_dx,'numpy')
f_dz_dy = sp.lambdify((x,y),dz_dy,'numpy')
dx = f_dz_dx(X,Y)
dy = f_dz_dy(X,Y)
ax2 = fig.add_subplot(232)
stream_lines = ax2.streamplot(
    X,
    Y,
    -dx,
    -dy,
    linewidth=0.5,
    color='y'
)
ax2.contourf(X,Y,z)
ax3 = fig.add_subplot(235)
stream_lines = ax3.streamplot(
    X,
    Y,
    -dx,
    -dy,
    linewidth=0.5,
    color='red'
)
ax3.contour(X,Y,z,levels = 20)

ax4 = fig.add_subplot(233)
x = np.arange(-5, 5, 0.3)
y = np.arange(-5, 5, 0.3)
Z1 = 1/((x+2)**2 + 0**2 + eps) - 1/((x-2)**2 + 0**2 + eps)
Z2 = 1/((2+2)**2 + y**2 + eps) - (1/((2-2)**2 + y**2 + eps))
Z3 = (1/((-2+2)**2 + y**2 + eps)) - 1/((-2-2)**2 + y**2 + eps)
ax4.plot(x,Z2)
ax4.plot(x,Z3)
ax4.set_title('yoz投影')


ax5 = fig.add_subplot(236)
x = np.arange(-5, 5, 0.3)
y = np.arange(-5, 5, 0.3)
ax5.plot(y,Z1)

ax5.set_title('xoz投影')

# ax.legend()
ax2.grid()
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()

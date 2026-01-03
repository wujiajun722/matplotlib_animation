import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


x = np.arange(-5, 5, 0.3)
y = np.arange(-5, 5, 0.3)
eps=1e-2 #防止奇点附近值过大
# 梯度函数
X, Y = np.meshgrid(x, y)
z =  1/((X+2)**2 + Y**2 + eps) + 1/((X-2)**2 + Y**2 + eps)
fig = plt.figure(figsize=(15, 6))
ax = fig.add_subplot(121,projection = '3d')
ax.set_xlim(-5,5)
ax.set_ylim(-5,5)
ax.plot_surface(X,Y,z,cmap = 'viridis')
x,y = sp.symbols('x y')
u = 1/((x+2)**2 + y**2 + eps) + 1/((x-2)**2 + y**2 + eps)
dz_dx = sp.diff(u,x)
dz_dy = sp.diff(u,y)
f_dz_dx = sp.lambdify((x,y),dz_dx,'numpy')
f_dz_dy = sp.lambdify((x,y),dz_dy,'numpy')
dx = f_dz_dx(X,Y)
dy = f_dz_dy(X,Y)
ax2 = fig.add_subplot(122)
stream_lines = ax2.streamplot(
    X,
    Y,
    -dx,
    -dy,
    linewidth=0.5,
)

# ax.legend()
ax2.grid()
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()

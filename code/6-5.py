import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from mpl_toolkits.mplot3d import Axes3D
import os
# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

x = np.arange(-2,2,0.2)
y = np.arange(-4,4,0.2)
X,Y = np.meshgrid(x,y)
Z = np.sin(X) + np.cos(Y)

Z1 = np.sin(0) + np.cos(y)
Z2 = np.sin(x) + np.cos(0)

fig = plt.figure(figsize=(16,9))
ax = fig.add_subplot(231)
# ax.contourf(X, Y, Z, levels=60, cmap='viridis')  # 使用contourf填充等高线
ax.contour(X,Y,Z,levels = 30)

ax2 = fig.add_subplot(132,projection = '3d')
ax2.plot_surface(X,Y,Z,cmap='viridis')
ax2.set_title('$sin(x) + cos(x)$')
ax2.set_xlabel('X轴')
ax2.set_ylabel('Y轴')
ax2.set_zlabel('Z轴')
# 绘制3D曲面和线框图（可选）


ax3 = fig.add_subplot(234)
x,y = sp.symbols('x y')
u = sp.sin(x) + sp.cos(y)
du_dx = sp.diff(u,x)
du_dy = sp.diff(u,y)
f_dx = sp.lambdify((x,y),du_dx,'numpy')
f_dy = sp.lambdify((x,y),du_dy,'numpy')
dx = f_dx(X,Y)
dy = f_dy(X,Y)
ax3.streamplot(X,Y,-dx,-dy)

ax4 = fig.add_subplot(233)
x = np.arange(-2,2,0.2)
y = np.arange(-4,4,0.2)
ax4.plot(x,Z2)
ax4.set_title('xoz投影')


ax5 = fig.add_subplot(236)
x = np.arange(-2,2,0.2)
y = np.arange(-4,4,0.2)
ax5.plot(y,Z1)
ax5.set_title('yoz投影')

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()

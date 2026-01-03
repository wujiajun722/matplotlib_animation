import matplotlib.pyplot as plt
import numpy as np
import os

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

ax = plt.figure().add_subplot(projection='3d')


x = np.arange(-1,1,0.15)
y = np.arange(-1,1,0.15)
z = [-1,0.5]

X,Y,Z = np.meshgrid(x,y,z)

ax.text(0,0,1,r"竖直向上电路I，电流方向：(0,0,1)")
# Make the direction data for the arrows
u = -Y
v = X
w = Z * 0
B_norm = np.sqrt(u**2 + v**2)

ax.quiver(X, Y, Z, u, v/B_norm, w, length=0.1)
ax.quiver(0,0,1,0,0,1,color = 'y',length = 1)

x_line = np.zeros(x.shape)
y_line = np.zeros(x.shape)
z_line = x * 1.5
ax.plot(x_line,y_line,z_line,'r-',linewidth = 5)

# ax.view_init(elev=90, azim=45)  # elev是仰角，azim是方位角
ax.view_init(elev=10, azim=45)  # elev是仰角，azim是方位角

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
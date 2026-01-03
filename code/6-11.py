import matplotlib.pyplot as plt
import numpy as np
import os

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

ax = plt.figure().add_subplot(projection='3d')


x = np.arange(-1.5,1.5,0.15)
y = np.arange(-1.5,1.5,0.15)
z = [-0.5]

X,Y,Z = np.meshgrid(x,y,z)

ax.text(-1,0,1,r"竖直向上电路I，电流方向：(0,0,1)")
ax.text(1,0,1,r"竖直向上电路I，电流方向：(0,0,1)")
# Make the direction data for the arrows
# 将网格坐标转换为相对于点 (-1, 0) 的坐标
################################################
u1 = -Y-1
v1 = X + 1
w1 = Z * 0
B_norm1 = np.sqrt((X+1)**2 + Y**2)
u2 = Y+1
v2 = -X + 1
w2 = Z * 0
B_norm2 = np.sqrt((X-1)**2 + Y**2)

ax.quiver(X, Y, Z, (u1+1)/B_norm1 - (u2-1)/B_norm2, v1/B_norm1 - v2/B_norm2, w2, length=0.1)
ax.quiver(-1,0,1,0,0,1,color = 'y',length = 1)
ax.quiver(1,0,1,0,0,1,color = 'y',length = 1)
x_line = np.zeros(x.shape)
y_line = np.zeros(x.shape)
z_line = x * 1.5
ax.plot(x_line-1,y_line,z_line,'r-',linewidth = 5)
ax.plot(x_line+1,y_line,z_line,'r-',linewidth = 5)
# ax.view_init(elev=90, azim=45)  # elev是仰角，azim是方位角
ax.view_init(elev=30, azim=45)  # elev是仰角，azim是方位角

# ax.set_xlim(2,4)
# ax.set_ylim(-4,-2)
ax.set_xlabel('x轴')
ax.set_ylabel('y轴')
ax.set_zlabel('z轴')
ax.set_title('两根载流直导线周围磁场')

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
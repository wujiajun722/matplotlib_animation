import matplotlib.pyplot as plt
import numpy as np
import os

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

ax = plt.figure().add_subplot(projection='3d')


x = np.arange(-2,2,0.15)
y = np.arange(-2,2,0.15)
z = [0]

X,Y,Z = np.meshgrid(x,y,z)

ax.text(0,0,1,r"环形电流")
#################################
# (-1,-1)
u1 = -(Y+1)-1
v1 = (X+1)-1
w1 = Z * 0
B_norm1 = np.sqrt((X+1)**2 + (Y+1)**2)
#################################
# (1,-1)
u2 = -(Y+1)+1
v2 = (X-1)-1
w2 = Z * 0
B_norm2 = np.sqrt((X-1)**2 + (Y+1)**2)
#################################
#################################
# (-1,1)
u3 = -(Y-1)-1
v3 = (X+1)+1
w3 = Z * 0
B_norm3 = np.sqrt((X+1)**2 + (Y-1)**2)
#################################
# (1,1)
u4 = -(Y-1)+1
v4 = (X-1)+1
w4 = Z * 0
B_norm4 = np.sqrt((X-1)**2 + (Y-1)**2)
#################################

# 异性相吸
ax.quiver(X, Y, Z, (u1+1)/B_norm1 - (u2-1)/B_norm2 + (u3+1)/B_norm3 - (u4-1)/B_norm4, (v1+1)/B_norm1 - (v2+1)/B_norm2 + (v3-1)/B_norm3 - (v4-1)/B_norm4, w1, length=0.1)
# 同性相斥
# ax.quiver(X, Y, Z, (u1+1)/B_norm1 - (u2-1)/B_norm2 - (u3+1)/B_norm3 + (u4-1)/B_norm4, (v1+1)/B_norm1 - (v2+1)/B_norm2 - (v3-1)/B_norm3 + (v4-1)/B_norm4, w1, length=0.1)
# ax.quiver(X, Y, Z, (u2-1)/B_norm2, (v2+1)/B_norm2, w1, length=0.1)
ax.quiver(0,1,1,1,0,0,length = 0.3,color = 'y',linewidth = 2)
ax.quiver(0,-1,1,1,0,0,length = 0.3,color = 'y',linewidth = 2)
theta = np.arange(0,2*np.pi,0.01)
x_circle = np.cos(theta)
y_circle1 = np.zeros(x_circle.shape)-1
y_circle2 = np.zeros(x_circle.shape)+1
z_circle = np.sin(theta)
ax.plot(x_circle,y_circle1,z_circle,'r-',linewidth = 5)
ax.plot(x_circle,y_circle2,z_circle,'r-',linewidth = 5)

ax.view_init(elev=45, azim=45)  # elev是仰角，azim是方位角
# ax.view_init(elev=10, azim=45)  # elev是仰角，azim是方位角

ax.set_xlabel('x轴')
ax.set_ylabel('y轴')
ax.set_zlabel('z轴')
ax.set_title('两匝线圈周围磁场')

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
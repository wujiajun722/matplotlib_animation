import numpy as np
import matplotlib.pyplot as plt
import os
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

# 定义一维的x和y坐标数组
x = np.arange(-2, 2, 1)
y = np.arange(-2,1,1.5)

# 利用np.meshgrid生成二维网格
X, Y= np.meshgrid(x, y)
norm = np.sqrt(X**2 + Y**2)
# 创建图形和三维坐标轴
fig = plt.figure(figsize=(16,6))
ax = fig.add_subplot(131)
ax.set_aspect('equal')
ax.quiver(X,Y,X/norm,Y/norm,color = 'b')
# 展开网格为点坐标
x_points = X.flatten()
y_points = Y.flatten()

# 绘制从每个点到原点的连线
for x_p, y_p in zip(x_points, y_points):
    ax.plot([0, x_p], [0, y_p], color='gray', linestyle='--', alpha=0.5)
u = -Y
v = X
norm = np.sqrt(u**2 + v**2)
ax.quiver(X,Y,u/norm,v/norm,color = 'r')
ax.scatter(0,0,c = 'r')
ax.text(0,0,"(0,0)")

##########################################
# 原点平移到(-1,0)
X = X+1
norm = np.sqrt(X**2 + Y**2)
ax2 = fig.add_subplot(132)
ax2.set_aspect('equal')
ax2.quiver(X,Y,X/norm,Y/norm,color = 'b')
ax2.scatter(0,0,c = 'r')
ax2.text(0,0,"(0,0)")
# 展开网格为点坐标
x_points = X.flatten()
y_points = Y.flatten()

# 绘制从每个点到原点的连线
for x_p, y_p in zip(x_points, y_points):
    ax2.plot([0, x_p], [0, y_p], color='gray', linestyle='--', alpha=0.5)
##########################################
# 绕着现在的原点逆时针旋转90度
u = -Y
v = X
norm = np.sqrt(u**2 + v**2)
ax2.quiver(X,Y,u/norm,v/norm,color = 'r')
##########################################
# 原点平移回去
X = X-1
norm = np.sqrt(X**2 + Y**2)
ax3 = fig.add_subplot(133)
ax3.set_aspect('equal')
ax3.quiver(X,Y,X+1,Y,color = 'b')
ax3.scatter(0,0,c = 'r')
ax3.text(0,0,"(0,0)")
# 展开网格为点坐标
x_points = X.flatten()
y_points = Y.flatten()
u = -Y-1
v = X+1
# 绘制从每个点到原点的连线
for x_p, y_p in zip(x_points, y_points):
    ax3.plot([-1, x_p], [0, y_p], color='gray', linestyle='--', alpha=0.5)
#########################################

norm = np.sqrt(u**2 + v**2)
ax3.quiver(X,Y,(u-(-1))/norm,(v-0)/norm,color = 'r')
#########################################
# X不变，Y不变，u=-Y-1，v=X+1

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()
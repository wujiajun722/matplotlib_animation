import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import os
# 设置中文字体，例如使用“SimHei”

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


# 定义磁场函数
def magnetic_field1(x, y):
    # 假设的磁场函数，这里使用简单的线性函数作为示例
    Bx = -y-1
    By = x+1
    return Bx, By

# 创建网格
x = np.linspace(-3, 3, 20)
y = np.linspace(-3, 3, 20)
X, Y = np.meshgrid(x, y)

# 计算磁场矢量
Bx1, By1 = magnetic_field1(X, Y)
B_norm1 = np.sqrt((X+1)**2 + Y**2)
# 绘制磁场线
fig,ax = plt.subplots()
# density决定流线的密度
# ax.streamplot(X,Y,Bx,By,density = 0.5)
# ax.quiver(X, Y, (Bx1+1)/B_norm1, By1/B_norm1, color='b',scale = 30)
#################################################
# 定义磁场函数
def magnetic_field2(x, y):
    # 假设的磁场函数，这里使用简单的线性函数作为示例
    Bx = y+1
    By = -x+1
    return Bx, By

# 计算磁场矢量
Bx2, By2 = magnetic_field2(X, Y)
B_norm2 = np.sqrt((X-1)**2 + Y**2)

# ax.streamplot(X,Y,Bx,By,density = 0.5)
ax.quiver(X, Y, (Bx2-1)/B_norm2 - (Bx1+1)/B_norm1, By2/B_norm2 - By1/B_norm1, color='b',scale = 30)
#################################################
ax.set_aspect(1)
# plt.quiver(X,Y,Bx,By,scale = 100)
# 设置图形标题和标签
ax.set_title('两根载流直导线')
ax.set_xlabel('X轴')
ax.set_ylabel('Y轴')
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.grid(color='gray', linestyle='--', linewidth=0.5)
ax.plot(-1,0,'ro',linewidth = 10,markersize=5)
ax.plot(1,0,'ro',linewidth = 10,markersize=5)
# 显示图形
circle1 = Circle((-1,0),0.2,fill = False,color = 'r')
circle2 = Circle((1,0),0.2,fill = False,color = 'r')
ax.add_patch(circle1)
ax.add_patch(circle2)
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()

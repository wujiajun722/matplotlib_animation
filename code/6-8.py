import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import os
# 设置中文字体，例如使用“SimHei”

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


# 定义磁场函数
def magnetic_field(x, y):
    # 假设的磁场函数，这里使用简单的线性函数作为示例
    Bx = -y
    By = x
    return Bx, By

# 创建网格
x = np.linspace(-3, 3, 20)
y = np.linspace(-3, 3, 20)
X, Y = np.meshgrid(x, y)

# 计算磁场矢量
Bx, By = magnetic_field(X, Y)
B_norm = np.sqrt(Bx**2 + By**2)
# 绘制磁场线
fig,ax = plt.subplots()
# density决定流线的密度
# ax.streamplot(X,Y,Bx,By,density = 0.5)
ax.quiver(X, Y, Bx/B_norm, By/B_norm, color='b',scale = 30)
ax.set_aspect(1)
# plt.quiver(X,Y,Bx,By,scale = 100)
# 设置图形标题和标签
ax.set_title('磁感线')
ax.set_xlabel('X轴')
ax.set_ylabel('Y轴')
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.grid(color='gray', linestyle='--', linewidth=0.5)
ax.plot(0,0,'ro',linewidth = 10,markersize=5)
# 显示图形
circle = Circle((0,0),0.2,fill = False,color = 'r')
ax.add_patch(circle)
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
# ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)
plt.show()

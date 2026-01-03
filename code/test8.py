import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D

# 创建图形和3D坐标轴
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 生成数据
x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)
z = np.zeros_like(x)

# 初始化线条对象
line, = ax.plot(x, y, z, 'blue')

# 设置坐标轴范围
ax.set_xlim([0, 2 * np.pi])
ax.set_ylim([-1.5, 1.5])
ax.set_zlim([-1, 1])

# 定义动画更新函数
def update(num, x, y, line):
    # 旋转数据
    y_rotated = y * np.cos(num / 10.0) + z * np.sin(num / 10.0)
    z_rotated = -y * np.sin(num / 10.0) + z * np.cos(num / 10.0)
    
    # 更新线条数据
    line.set_data(x, y_rotated)
    line.set_3d_properties(z_rotated)
    
    return line,

# 创建动画对象
ani = FuncAnimation(fig, update, frames=100, fargs=(x, y, line), interval=50, blit=False)

# 显示动画
plt.show()

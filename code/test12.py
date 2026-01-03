import numpy as np
import matplotlib.pyplot as plt

# 定义一维的 x 和 y 坐标数组
x = np.linspace(-5, 5, 11)  # 生成从 -5 到 5 的 11 个等间距的点
y = np.linspace(-5, 5, 11)  # 同样生成从 -5 到 5 的 11 个等间距的点

# 使用 np.meshgrid 生成二维网格
X, Y = np.meshgrid(x, y)

# 绘制网格
plt.figure(figsize=(8, 8))  # 设置图形的大小
# plt.mesh(X, Y, color='lightgrey')  # 绘制网格线，颜色为浅灰色
Z = X + Y
plt.pcolormesh(X, Y, Z, shading='auto', cmap='viridis', edgecolors='lightgrey', linewidth=0.5)

plt.scatter(X, Y, color='blue', s=10)  # 在网格点上绘制散点，颜色为蓝色，大小为 10

# 设置图形的标题和坐标轴标签
plt.title('2D Mesh Grid')
plt.xlabel('X axis')
plt.ylabel('Y axis')

# 显示图形
plt.grid(True)  # 显示坐标轴的网格线
plt.show()

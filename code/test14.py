import numpy as np
import matplotlib.pyplot as plt

# 创建一个二维网格
x = np.linspace(0, 4, 5)  # 假设x的范围从0到4，分为5个点
y = np.linspace(0, 4, 5)  # 假设y的范围从0到4，分为5个点
x_grid, y_grid = np.meshgrid(x, y)

# 展开网格为点坐标
x_points = x_grid.flatten()
y_points = y_grid.flatten()

# 创建一个图形
fig, ax = plt.subplots()

# 绘制从每个点到原点的连线
for x_p, y_p in zip(x_points, y_points):
    ax.plot([0, x_p], [0, y_p], color='gray', linestyle='--', alpha=0.5)

# 绘制网格点（可选）
ax.scatter(x_points, y_points, color='blue', marker='o', s=20)

# 隐藏坐标轴（可选）
ax.axis('off')

# 设置图形的其他样式（可选）
ax.set_aspect('equal')
ax.set_xlim(-1, 5)
ax.set_ylim(-1, 5)

# 显示图形
plt.show()

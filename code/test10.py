import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 定义两个三维向量
v1 = np.array([1, 0,0])
v2 = np.array([0, 1,0])

# 计算叉乘
v3 = np.cross(v1, v2)

# 打印结果
print("v1:", v1)
print("v2:", v2)
print("v1 x v2 =", v3)

# 可视化向量
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 绘制原始向量
# ax.quiver(0, 0, 0, v1, v1, v1, color='r', label='v1')
# ax.quiver(0, 0, 0, v2, v2, v2, color='g', label='v2')

# # 绘制叉乘结果向量
ax.quiver(0, 0, 0, v3[0], v3[1], v3[2], color='b', label='v1 x v2')

# 设置坐标轴标签和图例
ax.set_xlabel('X Label')
ax.set_ylabel('Y Label')
ax.set_zlabel('Z Label')
ax.legend()

# 显示图形
plt.show()

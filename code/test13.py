import numpy as np
import matplotlib.pyplot as plt

# 假设 x 和 y 是定义网格的坐标数组
x = np.linspace(0, 4, 5)  # 例如：[0, 1, 2, 3, 4]
y = np.linspace(0, 4, 5)

# 生成网格
X, Y = np.meshgrid(x, y)

# 将网格坐标转换为相对于点 (-1, 0) 的坐标
X_rel = X - (-1)
Y_rel = Y - 0

# 应用逆时针旋转90度的变换
# 注意：这里我们直接交换了 X 和 Y，并且改变了 Y 的符号
X_rotated = -Y_rel
Y_rotated = X_rel

# 将旋转后的坐标转换回原始网格的坐标系统
X_final = X_rotated - 1
Y_final = Y_rotated

# X_final 和 Y_final 现在是旋转后的网格坐标
# 创建图形和三维坐标轴
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_aspect('equalxy')
ax.scatter(X,Y,c = 'b')
ax.scatter(X_final,Y_final,c = 'y')
ax.scatter(-1,0,c = 'r')
ax.text(-1,0,0,"原点")
plt.show()
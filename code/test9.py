import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
 
# 创建数据
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
 
# 3D 散点图
x = np.random.rand(100)
y = np.random.rand(100)
z = np.random.rand(100)
ax.scatter(x, y, z)
 
# 投影到XY平面
ax.plot(x, y, zs=0, zdir='z')
 
# 投影到XZ平面
ax.plot(x, z, zs=0, zdir='y')
 
# 投影到YZ平面
ax.plot(y, z, zs=0, zdir='x')
 
plt.show()
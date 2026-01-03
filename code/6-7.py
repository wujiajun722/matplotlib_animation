import numpy as np
import matplotlib.pyplot as plt

# 定义网格
x = np.linspace(-5, 5, 20)
y = np.linspace(-5, 5, 20)
X, Y = np.meshgrid(x, y)

# 定义电流强度和磁导率
I = 1
mu_0 = 4 * np.pi * 1e-7

# 计算磁场分量（这里使用近似公式）
# 注意：这个公式仅适用于远离导线端点的情况，并且忽略了z分量
Bx = mu_0 * I * Y / (2 * np.pi * (X**2 + Y**2))
By = -mu_0 * I * X / (2 * np.pi * (X**2 + Y**2))
B_norm = np.sqrt(Bx**2 + By**2)
# 绘制磁场线
plt.figure(figsize=(8, 8))
plt.quiver(X, Y, Bx/B_norm, By/B_norm, color='b')
plt.title('Magnetic Field Lines Around a Current-Carrying Straight Wire')
plt.xlabel('X (m)')
plt.ylabel('Y (m)')
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.grid(color = 'gray', linestyle = '--', linewidth = 0.5)
plt.show()

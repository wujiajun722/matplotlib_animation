import numpy as np
import matplotlib.pyplot as plt
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题
fig,ax = plt.subplots()
# 定义x和y的范围
x = np.linspace(-3,3, 1000)
y = np.linspace(-3,3, 1000)
X, Y = np.meshgrid(x, y)

# 爱心函数
Z = (X**2+Y**2-1)**3-X**2*Y**3


ax.set_xlim(-2,2)
ax.set_ylim(-2,2)
# 绘制等高线图
ax.contour(X, Y, Z, levels=[0], colors='red')
ax.set_title(r'隐函数：$(x^2+y^2-1)^3-x^2y^3=0$')
ax.set_aspect(1)

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 文件保存
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig("../figures/" + script_name)
plt.show()
import numpy as np
import matplotlib.pyplot as plt
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()
text = ax.text(1,1,r'$x = t^2$')
text = ax.text(1,0.7,r'$y = t$')
t = np.arange(-5,5,0.01)

# 设置p的值
p = 0.5
x = 2*p*t**2
y = 2*p*t

ax.set_xlim(0,7)
ax.set_ylim(-5,5)

ax.plot(x,y,label = '抛物线')
ax.set_title('抛物线')
ax.legend()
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

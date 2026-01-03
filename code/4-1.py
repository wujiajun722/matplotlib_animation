import numpy as np
import matplotlib.pyplot as plt
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()
text = ax.text(1,1,r'$x = 2cos( \theta )$')
text = ax.text(1,0.7,r'$y = 2sin( \theta )$')
t = np.arange(0,2*np.pi,0.01)
r = 2
x = r*np.cos(t)
y = r*np.sin(t)

ax.plot(x,y,label = '圆')
ax.set_title('圆')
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

import matplotlib.pyplot as plt
import numpy as np
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()

ax.set_xlim(-3,3)
ax.set_ylim(-3,3)

x = np.arange(-np.pi,np.pi,0.01)
y1 = 2*x
y2 = x**2
y3 = np.sin(2*x)
y4 = x**(1/2)

line1,line2,line3,line4 = ax.plot(x,y1,x,y2,x,y3,x,y4)
line1.set_label('$y = 2x$')
line2.set_label('$y = x^2$')
line3.set_label('$y = sin(x)$')
line4.set_label('$y = \sqrt{x}$')


ax.legend()
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 文件保存
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig("../figures/" + script_name)

plt.show()

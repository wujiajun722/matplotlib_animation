import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

# 创建图形和轴
fig, ax = plt.subplots()
line, = ax.plot([],[],lw = 2)
ax.set_xlim(-3, 3)  # 设置x轴的范围
ax.set_ylim(-1.5, 1.5)     # 设置y轴的范围
text = ax.text(2, 0.5, '$y=sin(x)$', fontsize=12, ha='center')  # 初始文本位置和内容


# 初始化一个点
def init():
    x = np.arange(-np.pi,np.pi,.01)
    y = np.sin(x)
    line.set_data([x],[y])
    return line,


def update(frame):
    x = np.arange(-np.pi,np.pi,.01)
    y = np.sin(frame * 0.03 * x)
    line.set_data(x,y)
    text.set_text('$y=sin('+str(round(frame*0.03,2))+'x)$')
    return line,


# 创建动画对象
ani = FuncAnimation(fig, update, frames=124, init_func=init, blit=True,interval=20)

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)

plt.show()
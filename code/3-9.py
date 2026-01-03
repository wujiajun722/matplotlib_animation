import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

# 创建图形和轴
fig, ax = plt.subplots()
ax.set_xlim(-np.pi,np.pi)  # 设置x轴的范围
ax.set_ylim(-1.5, 1.5)     # 设置y轴的范围
text = ax.text(2, 0.5, '坐标：'+'$(0,0)$', fontsize=12, ha='center')
 
# 初始化一个点
point, = ax.plot([], [],'bo')  # 创建一个蓝色的点
x = np.arange(-np.pi,np.pi,0.1)
y = np.sin(x)
ax.plot(x,y,'r-')
line_qie, = ax.plot([],[],'b-')
# 初始化函数，用来设置动画的初始状态
def init():
    x0 = -np.pi
    y0 = np.sin(x0)
    point.set_data([x0], [y0])  # 开始时点没有数据
    k = np.cos(x0)
    b = y0 - k * x0
    line_y = k * x + b
    line_qie.set_data([x],[line_y])
    return point,line_qie
 
# 更新函数，用来更新点的位置
def update(frame):
    x_point = frame/20 - np.pi  # x坐标按帧更新，乘以0.1以控制速度
    y_point = np.sin(x_point)     # y坐标是x的正弦值
    point.set_data([frame/20 - np.pi], [np.sin(frame/20 - np.pi)])  # 更新点的数据
    k = np.cos(x_point)
    b = y_point - k * x_point
    line_y = k * x + b
    line_qie.set_data([x],[line_y])


    text.set_text('坐标：'+'$('+str(round(x_point,2))+','+str(round(y_point,2))+')$')
    return point,line_qie
 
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
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

# 创建图形和轴
fig, ax = plt.subplots()

text = ax.text(0.5, 0.5, '坐标：'+'$(0,0)$', fontsize=12, ha='center')
 
# 初始化一个点
point, = ax.plot([], [],'bo')  # 创建一个蓝色的点
t = np.arange(-np.pi,np.pi,0.01)
a,b = 4,2
x = a/np.cos(t)
y = b*np.tan(t)
ax.plot(x,y,'r-')

ax.set_xlim(-10,10)
ax.set_ylim(-8,8)

# 初始化函数，用来设置动画的初始状态
def init():
    point.set_data([], [])  # 开始时点没有数据
    return point,
 
# 更新函数，用来更新点的位置
def update(frame):
    t = frame*0.01  # x坐标按帧更新，乘以0.1以控制速度
    x_point = a/np.cos(t)     # y坐标是x的余弦值
    y_point = b*np.tan(t)     # y坐标是x的正弦值
    point.set_data([x_point], [y_point])  # 更新点的数据
    
    text.set_text('坐标：'+'$('+str(round(x_point,2))+','+str(round(y_point,2))+')$')
    return point,
 
# 创建动画对象
ani = FuncAnimation(fig, update, frames=np.linspace(0,628,314), init_func=init, blit=True,interval=20)

ax.set_aspect(1)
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
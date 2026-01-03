import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os
from direction_unit import def_direction_unit
from matplotlib.patches import FancyArrowPatch

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

# 创建图形和轴
fig, ax = plt.subplots()

text = ax.text(0.5, 0.5, '坐标：'+'$(0,0)$', fontsize=12, ha='center')
 
# 初始化一个点
point, = ax.plot([], [],'bo')  # 创建一个蓝色的点
t = np.arange(-np.pi,np.pi,0.01)
x = np.cos(t)
y = np.sin(t)
ax.plot(x,y,'r-')
# 把点都收集一下
x_point_qiedian = []
y_point_qiedian = []
arrow = def_direction_unit(start_point=(0,0),end_point=(2,0),arrow_length=0.5)
ax.add_patch(arrow)
# 初始化函数，用来设置动画的初始状态
def init():
    t0 = -np.pi
    x0 = np.cos(t0)
    y0 = np.sin(t0)
    point.set_data([x0], [y0])  # 开始时点没有数据
    x_point_qiedian.append(x0)
    y_point_qiedian.append(y0)
    
    return point,
 
# 更新函数，用来更新点的位置
def update(frame):
    t = frame*0.01  # x坐标按帧更新，乘以0.1以控制速度
    x0 = np.cos(t+0.01)
    y0 = np.sin(t+0.01)
    x_point = np.cos(t)     # y坐标是x的余弦值
    y_point = np.sin(t)     # y坐标是x的正弦值
    point.set_data([x_point], [y_point])  # 更新点的数据
    # 根据两个点坐标结合direction_unit画箭头
    arrow1 = def_direction_unit(start_point=(x0,y0),end_point=(x_point,y_point),arrow_length=0.5)
    # 根据arrow1找到箭头的起点和终点
    qidian = arrow1.get_path().vertices[0]
    zhongdian = arrow1.get_path().vertices[-2]
    arrow.set_positions((qidian),(zhongdian))
    ax.add_patch(arrow)
    text.set_text('坐标：'+'$('+str(round(x_point,2))+','+str(round(y_point,2))+')$')
    # 将切点的坐标和箭头更新
    return point,arrow
 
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
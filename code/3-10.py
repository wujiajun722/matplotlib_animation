import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# 创建图形窗口和绘制对象
fig,ax = plt.subplots()
line, = ax.plot([],[],lw = 2)
point, = ax.plot([],[],'ro')
line_qie, = ax.plot([],[],'r-')

# 初始化函数
def init():
    ax.set_xlim(0,2*np.pi)
    ax.set_ylim(-2,2)
    x = np.linspace(0,2 * np.pi,100)
    y = np.sin(x)
    line.set_data(x,y)
    x_point = 0
    y_point = np.sin(x_point)
    point.set_data([x_point],[y_point])
    k = np.cos(x_point)
    b = y_point - k * x_point
    line_y = k * x + b
    line_qie.set_data(x,line_y)

    return line,point,line_qie
    pass
    

# 更新函数
def update(frame):
    x = np.linspace(0,2 * np.pi,100)
    y = np.sin(x + frame / 10)
    line.set_data(x,y)
    point.set_data([0],[y[0]])
    x0 = 0
    k = np.cos(x0 + frame / 10)
    b = y[0] - k * 0
    line_y = k * x + b
    line_qie.set_data(x,line_y)

    return line,point,line_qie
    pass

# 创建动画对象  frames相当于np.linespace(0,126,1)
ani = FuncAnimation(fig,update,frames=100,init_func=init,blit = True, interval=20)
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
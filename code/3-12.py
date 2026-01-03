import numpy as np
import matplotlib.pyplot as plt
import os
from matplotlib.animation import FuncAnimation

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()
x = np.arange(-8,8,0.01)
# x_points = np.linspace(0,2*np.pi,100)
y1 = 0.01*x**3 - 0.05*x**2 + 0.03*x + np.sin(x)
line1, = plt.plot(x,y1)

y2 = 0.25*x -0.5
line2, = plt.plot(x,y2)
close_point = np.where(np.isclose(y1, y2,atol=1e-2))

x_intersects = x[close_point]
y_intersects = y1[close_point]
points, = plt.plot(x_intersects,y_intersects,'ro')

ax.set_xlim(-8,8)
ax.set_ylim(-10,5)
def update(frame):
    x = np.arange(-8,8,0.01)
    y1 = 0.01*x**3 - 0.05*x**2 + 0.03*x + np.sin(x)
    line1.set_data(x,y1)
    y2 = np.tan(0.01 * frame)*x
    line2.set_data(x,y2)
    close_point = np.where(np.isclose(y1, y2,atol=1e-2))
    x_intersects = x[close_point]
    y_intersects = y1[close_point]
    points.set_data(x_intersects,y_intersects)
    return line1,line2,points
    pass

ani = FuncAnimation(fig,update,frames=628,blit = True, interval=20)



ax.set_aspect(1)
ax.set_title('交点')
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

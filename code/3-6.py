import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# 创建图形窗口和绘制对象
fig,ax = plt.subplots()
line, = ax.plot([],[],lw = 2)
a,h,b = 1,1,1
text = ax.text(2, 0.5, '$y=(x-1)^2+1$', fontsize=12, ha='center')  # 初始文本位置和内容

# 初始化函数
def init():
    ax.set_xlim(-3,3)
    ax.set_ylim(-1,6)
    x = np.linspace(-4,4,100)
    
    y = a * (x-h)**2 + b
    line.set_data([x],[y])
    return line,
    pass
    

# 更新函数
def update(frame):
    x = np.linspace(-4,4,100)
    y = a * (x-h + frame *0.03)**2 + b
    line.set_data(x,y)
    text.set_text('$y=(x+('+((str(round(frame*0.03-1,2))))+'))^2+1$')
    return line,
    pass
    

# 创建动画
ani = FuncAnimation(fig,update,frames=100,init_func=init,blit = True, interval=20)
# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig('../figures/' + script_name)
ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=30)

plt.show()
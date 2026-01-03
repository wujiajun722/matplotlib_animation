import numpy as np
import matplotlib.pyplot as plt

import matplotlib.animation as animation
import os

N = 100
frn = 100 # frame number of the animation

x = np.linspace(-3,3,N+1)
x, y = np.meshgrid(x, x)
zarray = np.zeros((N+1, N+1, frn))

f = lambda x,y : np.sqrt(x**2 + y**2)

for i in range(frn):
    zarray[:,:,i] = 0.5 + (0.5*np.sin(2*f(x,y)))*np.cos(i*0.1)
    
def update_plot(frame_number, zarray, plot):
    plot[0].remove()
    plot[0] = ax.plot_surface(x, y, zarray[:,:,frame_number], cmap="magma")

fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection='3d')

plot = [ax.plot_surface(x, y, zarray[:,:,0], color='0.75', rstride=1, cstride=1)]
ax.set_zlim(0,1.1)
ani = animation.FuncAnimation(fig, update_plot, frn, fargs=(zarray, plot) )


# 依照文件名保存视频文件
script_name = os.path.splitext(os.path.basename(__file__))[0]
fig.savefig('../figures/' + script_name)
ani.save("../videos/" + script_name + ".mp4", writer='ffmpeg', fps=10)
plt.show()
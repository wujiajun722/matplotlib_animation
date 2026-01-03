import numpy as np
import matplotlib.pyplot as plt
import os

# 如果想要画出一条三角函数图像y=3sin(x)+1
fig,ax = plt.subplots()

A = 2
k = -1
ax.set_xlim(-3,3)
ax.set_ylim(-2,2)
x = np.arange(-3,3,0.01)
y = A*np.sin(k*x)
line, = ax.plot(x,y,'r-')
ax.grid()
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig(r'./figures/' + script_name)
plt.show()
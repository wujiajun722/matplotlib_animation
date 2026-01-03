import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题


fig = plt.figure()
ax3d = fig.add_subplot(projection = '3d')

I = np.array([0,0,1])
ax3d.text(0.1,0.1,1.1,'电流$I$')
r = np.array([0,-1,0])
ax3d.text(r[0],r[1],r[2]+0.1,'位置向量$r$')

B = np.cross(I,r)
ax3d.text(B[0]+r[0],B[1]+r[1],B[2]+r[2],'磁场$B$')

# ax3d.plot([0,r[0]],[0,r[1]],[0,r[2]],'r-')
ax3d.quiver(0,0,0,r[0],r[1],0,color = 'r',linewidth = 1,label = 'r')

ax3d.quiver(0,0,0,I[0],I[1],I[2],color = 'y',linewidth = 2,label = "电流")
ax3d.quiver(r[0],r[1],r[2],B[0],B[1],B[2])


ax3d.set_xlim(-1,1)
ax3d.set_ylim(-1,1)
ax3d.set_zlim(-1,1)

ax3d.legend()
plt.show()
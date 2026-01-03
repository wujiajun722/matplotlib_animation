import matplotlib.pyplot as plt
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()
# 添加坐标标题
ax.set_xlabel("X轴",x = 1)
ax.set_ylabel("Y轴",y = 1)
ax.set_title("标题")

ax.set_xlim(-2,2)
ax.set_ylim(-1.4,1.4)
# 在原点处添加一个文本
ax.text(0,0,'这是一个文本')
# 将原点点红
ax.plot(0,0,'ro')
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
 

script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig(r"../figures/" + script_name)
plt.show()
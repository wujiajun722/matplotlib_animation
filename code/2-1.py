import matplotlib.pyplot as plt
import os

fig,ax = plt.subplots()

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

# 接下来是您的绘图代码...
ax.set_title('中文标题')
ax.set_xlabel('中文x轴标签')
ax.set_ylabel('中文y轴标签')
# 在坐标图里添加文本
ax.set_xlim(-1,1)
ax.set_ylim(-1,1)
ax.text(0,0,'这是一个文本')
ax.grid()
# 文件保存
script_name = os.path.splitext(os.path.basename(__file__))[0]
script_name += '.png'

plt.savefig("../figures/" + script_name)
# plt.savefig("../figures/" + script_name)
plt.show()
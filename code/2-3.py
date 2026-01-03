import matplotlib.pyplot as plt
import os

# 设置中文字体，例如使用“SimHei”
plt.rcParams['font.sans-serif'] = ['SimHei']  # 添加'SimHei'到字体列表
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示为□的问题

fig,ax = plt.subplots()
x = [-3,-2,-1,0,1,2,3]
y = [-5,-3,-2,3,8,9,10]

ax.plot(x, y, marker='o', linestyle=':', color='blue')
ax.plot(x,y,linestyle = ":",color = 'red')

for i in x:
    plt.text(x[i],y[i],(x[i],y[i]),ha='center', va='bottom')
    pass
# 添加一些标题，说明，支持latex语法
ax.set_title('箭头Arrow')
# plt.arrow()添加箭头，head_width和head_length分别描述箭头的宽度和长度
# fc箭头的颜色，ec箭头边框的颜色
ax.arrow(1, 6.8, 0, 0.9, head_width=0.1, head_length=0.2, fc='blue', ec='red')
ax.text(1, 6.8,'这里有一个点')
# annotate()方法 注释也可以生成箭头，但是箭头的形态是固定的
ax.annotate(text = f'（x:{2}，y:{9}）', xy=(2, 9), xytext=(2.8, 8.),arrowprops=dict(facecolor='green', shrink=0.1))

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
#改变坐标轴的位置
ax.spines['bottom'].set_position(('data', 0))
ax.spines['left'].set_position(('data', 0))
# 文件保存
script_name = os.path.splitext(os.path.basename(__file__))[0]
plt.savefig("../figures/" + script_name)

plt.show()
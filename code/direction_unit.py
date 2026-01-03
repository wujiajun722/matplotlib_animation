import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np
import os



def def_direction_unit(start_point = (0, 0),end_point = (2, 0),arrow_length = 1):    
    # 计算箭头的方向向量
    direction = np.array(end_point) - np.array(start_point)
    direction_unit = direction / np.linalg.norm(direction)  # 单位化方向向量
    # 计算箭头的终点，保持从起点出发，长度为arrow_length
    end_point_fixed = start_point + direction_unit * arrow_length
    # 创建FancyArrowPatch对象
    arrow = FancyArrowPatch(start_point, end_point_fixed, arrowstyle='->', mutation_scale=20)
    # 返回这个FancyArrowPatch对象
    return arrow
    pass


if __name__ == '__main__':
    # 直接调用
    arrow = def_direction_unit((0,0),(1,1))
    # 创建一个图和一个轴
    fig, ax = plt.subplots()
    ax.add_patch(arrow)
    
    # 设置轴的显示范围
    ax.set_xlim(-1,2)
    ax.set_ylim(-1,2)
    
    # 获取箭头路径并提取posA和posB
    path = arrow.get_path()
    vertices = path.vertices
    qidian = vertices[0]  # 起点坐标
    zhongdian = vertices[-2]  # 终点坐标
    print("起点坐标:", qidian)
    print("终点坐标:", zhongdian)
    ax.plot(qidian[0],qidian[1],'ro')
    ax.plot(zhongdian[0],zhongdian[1],'ro')
    ax.grid()
    
    # 文件保存
    script_name = os.path.splitext(os.path.basename(__file__))[0]
    plt.savefig(r"../figures/" + script_name)
    plt.show()
    
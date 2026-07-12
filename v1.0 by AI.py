# One-Eye Stronghold Finder in Minecraft Java improved by ChatGPT
'''
v1.0:
- Single Eye of Ender
- First stronghold ring
- Radius <= 2800
- Chunk alignment search
'''
import math


x_1 = int(input("输入抛起时的x坐标: "))
z_1 = int(input("输入抛起时的z坐标: "))

x_2 = int(input("输入落地时的x坐标: "))
z_2 = int(input("输入落地时的z坐标: "))


found = False

# 搜索半径
R = 10000


# ==========================
# 特殊情况：沿z轴飞行
# ==========================

if x_1 == x_2:

    # x必须是16的倍数，否则不可能经过区块原点
    if x_1 % 16 != 0:
        print("该方向不存在满足条件的区块交点!")
        exit()

    else:

        if z_2 > z_1:     # 向北飞
            start = ((z_1 + 15) // 16) * 16
            end = z_1 + R
            step = 16

        else:             # 向南飞
            start = (z_1 // 16) * 16
            end = z_1 - R
            step = -16


        for z in range(start, end, step):

            print(f"可能的入口区块原点坐标: ({x_1},{z})")
            print(f"入口楼梯参考坐标: ({x_1+4},{z+4})")

            found = True


# ==========================
# 一般情况：斜向飞行
# ==========================

else:

    # 末影之眼轨迹直线
    k = (z_2 - z_1) / (x_2 - x_1)
    b = z_1 - k * x_1


    # 确定搜索方向

    if x_2 > x_1:     # 向东

        start = ((x_1 + 15) // 16) * 16
        end = x_1 + R
        step = 16

    else:             # 向西

        start = (x_1 // 16) * 16
        end = x_1 - R
        step = -16



    for x in range(start, end, step):

        # 判断是否仍在飞行方向上
        if (x - x_1) * (x_2 - x_1) < 0:
            continue


        # 理论z坐标
        z_real = k * x + b


        # 最近的16倍数
        z_block = round(z_real / 16) * 16


        # 判断直线是否经过该区块原点附近
        if abs(z_real - z_block) < 0.5:

            print(f"可能的入口区块原点坐标: ({x},{z_block})")
            print(f"入口楼梯参考坐标: ({x+4},{z_block+4})")

            found = True



if not found:
    print("该方向不存在满足条件的区块交点!")
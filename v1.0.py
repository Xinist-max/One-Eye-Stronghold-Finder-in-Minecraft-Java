#One-Eye Stronghold Finder in Minecraft
import math


x_1 = int(input("输入抛起时的x坐标:"))
z_1 = int(input("输入抛起时的z坐标:"))
x_2 = int(input("输入落地时的x坐标:"))
z_2 = int(input("输入落地时的z坐标:"))

found = False
R = 2800

#x坐标保持不变（沿 z 轴飞行）
if x_1 == x_2:  #特殊情况：如果抛起时的x坐标等于落地时的x坐标，则说明末影之眼是竖直向下落的
    if x_1%16 != 0:  #如果x坐标不是16的倍数，则说明末影之眼不可能落在要塞上
        print("该方向不存在满足条件的区块交点!")
        exit()
    else:
        if z_2 > z_1:  #向北飞
            end = R
            step = 16
            start = ((z_1+15)//16)*16
        else:  #向南飞
            end = -R
            step = -16
            start = (z_1//16)*16
        for z in range(start,end,step):
            print(f"可能的入口区块原点坐标为:({x_1},{z})")
            print(f"入口参考坐标:({x_1},{z})")
        exit()

#在水平平面内关于默认坐标轴“斜着”飞
#表示末影之眼经过的直线方程
k=(z_2-z_1)/(x_2-x_1)
b=z_1-k*x_1

if x_2 > x_1:  #向东飞
    end = R
    step = 16
    start = ((x_1+15)//16)*16
else:  #向西飞
    end = -R
    step = -16
    start = (x_1//16)*16

for x in range(start,end,step):#一般情况
    z = round(k*x+b)             #用循环表示出这条直线的方程，且保证z为整数。
    if z%16 == 0:   #判断是否为16的倍数
        print(f"可能的入口区块原点坐标为:({x},{z})")
        print(f"入口参考坐标:({x},{z})")
        found = True

if not found:
    print("该方向不存在满足条件的区块交点!")
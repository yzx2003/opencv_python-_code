# -*- coding: utf-8 -*-
"""
Created on Fri May 27 16:18:37 2022

@author: Asus
"""
#D:/test


# 代码9-1 轨面图像的预处理
import cv2
import numpy as np  # 导入需要用到的库
from scipy import optimize as op

picture_label = 5  # 指定要读取的图片的标签
mask_path = 'D:/test/GroundTruth/rail_' + str(picture_label) + '.jpg'
Rail_surface_image_path = 'D:/test/Rail_surface_images/rail_' + str(picture_label) + '.jpg'
img = cv2.imread(Rail_surface_image_path)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 读取数据并灰度化，注意虽然图像是灰度图像，但仍使用RGB三通道格式来保存，为了后续处理的方便，在此使用cvtColor函数将图像转化为单通道格式
img_gray = img_gray.T  # 转置图像矩阵，使图像由纵向变为横向

# 代码9-2 去除不均匀光照
img_gray2 = img_gray.copy()
for i in range(img_gray.shape[0]):
    t = np.median(img_gray[i])  # 计算该行的灰度中值，作为背景的评价标准
    for j in range(img_gray.shape[1]):
        if img_gray2[i][j] > 30 and img_gray2[i][j] > t - 50:
            img_gray2[i][j] = 255
# 背景像素点的值>30
# 以及略比中值减去50白的像素点的像素值设为255


img_gray3 = img_gray2.copy()


# 种子生长算法，将连通区域变白
def dfs(i, j, my_img, yuzhi=255):
    img = my_img.copy()
    N = len(img)
    M = len(img[0])
    img_flag = np.zeros_like(img)  # 记录点的使用
    shengzhang = []
    area = 1
    shengzhang.append([i, j])  # 记录种子点的位置

    while len(shengzhang) > 0:
        img[shengzhang[-1][0]][shengzhang[-1][1]] = 255
        img_flag[shengzhang[-1][0]][shengzhang[-1][1]] = 1
        # 种子点使用后将其像素值变为255
        # 并在img_flag记录信息
        x = shengzhang[-1][0]
        y = shengzhang[-1][1]
        shengzhang.pop()
        # 种子点使用完成，弹出种子点
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx = x + dx
                ny = y + dy
                # 使用8连通的方法填充像素点
                if 0 <= nx < N and 0 <= ny < M and img[nx][ny] < yuzhi:
                    # 将非纯白像素变为白色
                    area = area + 1
                    shengzhang.append([nx, ny])
    return area, img, img_flag


for i in list(range(img_gray.shape[0])[: 10]) + list(range(img_gray.shape[0])[-10:]):
    for j in range(img_gray.shape[1]):
        _, img_gray3, _ = dfs(i, j, img_gray3)

# 代码9-4 去除微小连通区域
# 去除微小连通区域
img_gray4 = img_gray3.copy()
min_area = 100
img_flag = np.zeros_like(img_gray)
label = 0  # 连通区域数量
for i in range(len(img_gray)):
    for j in range(len(img_gray[0])):
        if img_gray4[i][j] != 255 and img_flag[i][j] == 0:
            area, new_img, new_img_flag = dfs(i, j, img_gray4)  # 计算当前连通区域面积
            if area > min_area:  # 判断是否满足最小面积要求
                label = label + 1
                print(label)
                # 添加当前连通区域至连通区域标记，标记值为该连通区域编号
                img_flag = np.where(new_img_flag != 0, label, img_flag)
            else:
                print('area:{0}'.format(area))  # 显示连通区域的面积
                img_gray4 = new_img

import matplotlib.pyplot as plt
# 代码9-5 缺陷区域的灰度值统计
mask = cv2.imread(mask_path)
img = cv2.imread(Rail_surface_image_path)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # 灰度化
mask_gray = cv2.cvtColor(mask, cv2.COLOR_BGR2GRAY)
img_gray = img_gray.T
mask_gray = mask_gray.T


def plt_hist(img):
    fig = plt.figure()
    ax = fig.add_subplot(1, 1, 1)

    ax.hist(img.ravel(), 256, [0, 80])
    ax.set_title('rail_' + str(picture_label) + ' gray plot')
    fig.savefig(str(picture_label) + 'gray.png', dpi=400)


plt.show()

mask_bool = np.where(mask_gray > 200, True, False)
plt_hist(img_gray[mask_bool])

img_gray2 = np.where(mask_bool, img_gray, 255)
cv2.imshow('rail_' + str(picture_label), img_gray2)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 代码9-6 寻找初始种子点集
# 寻找初始种子生长点集
# 先找到所有灰度值在25下的像素点，然后在同一个连通区域的就将其去除，最后每一个联通区域只保留一个种子。
zhongzi_dict = {}
zhongzi_yuzhi = 25
for i in range(len(img_gray)):
    for j in range(len(img_gray[0])):
        if img_gray4[i][j] < zhongzi_yuzhi:
            # 找到一个符合条件的点后，将该点添加至字典内，键值为所在联通区域的编号
            if str(img_flag[i][j]) not in zhongzi_dict:
                # 判断该连通区域在字典内是否有存在符合条件的点
                zhongzi_dict[str(img_flag[i][j])] = []
            zhongzi_dict[str(img_flag[i][j])].append([i, j])
# 得到了连通区域与内部可用种子点的对应关系后，每个连通区域只保留一个种子点。
print('连通区域数量为：{0}'.format(len(zhongzi_dict.keys())))
# 每个连通区域选择的种子点最好在连通区域中心
zhongzi = []
# for i in range(len(zhongzi_dict.keys())):
for i in zhongzi_dict.keys():
    k = len(zhongzi_dict[i]) // 2
    zhongzi.append(zhongzi_dict[i][k])
print('选取的种子点为：', zhongzi)

# 代码9-7 计算并绘制上阈值-面积曲线
def area_of_gray(i, j, img, yuzhi):
    mianji = []
    last_img = img.copy()
    area = 0
    img_flag = np.zeros_like(img_gray)
    for huidu in range(yuzhi):
        if (huidu % 10 == 1):
            print('计算灰度进度为：', huidu)
        area, last_img, img_flag = dfs3(i, j, area, last_img, img_flag, huidu)
        mianji.append(area)
    data = np.array(mianji)
    #   print(data)
    data2 = np.sqrt(data)
    return data2


def area_plot(data):
    fig = plt.figure()
    ax = fig.add_subplot(1, 1, 1)
    ax.set_title('rail_' + str(picture_label) + ' area of gray')
    ax.set_ylabel('sqrt(y)')
    ax.plot(data, 'ko')
    fig.savefig('rail_' + str(picture_label) + 'area.png', dpi=400)

# 代码9-8 改进的计算上阈值-面积曲线的算法
# 为了在迭代中保存上个阈值的计算结果，使用改进的种子生长算法
def dfs3(i, j, s, img, img_flag, yuzhi):
    my_img = img.copy()  # 不改变原图，在图像副本上来计算面积
    my_flag = img_flag.copy()  # 使用img_flag来记录生长区域
    N = len(my_img)
    M = len(my_img[0])
    shengzhang = []  # 种子点的集合
    if my_img[i][j] < yuzhi:
        my_img[i][j] = 255
        shengzhang.append([i, j])
    # 寻找上次扩散的边界点
    find_nei = False
    find_wai = False
    for n in range(N):
        for m in range(M):
            if my_img[n][m] < yuzhi:
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        nx = n + dx
                        ny = m + dy
                        if 0 <= nx < N and 0 <= ny < M and my_flag[nx][ny] == 1:
                            # 要确定内部点处于上次生长的区域
                            find_nei = True
                        if 0 <= nx < N and 0 <= ny < M and my_flag[nx][ny] == 0:
                            find_wai = True
                if find_nei and find_wai:
                    shengzhang.append([n, m])
    while len(shengzhang) > 0:
        my_img[shengzhang[-1][0]][shengzhang[-1][1]] = 255
        x = shengzhang[-1][0]
        y = shengzhang[-1][1]
        my_flag[x][y] = 1
        s = s + 1
        shengzhang.pop()
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < N and 0 <= ny < M and my_img[nx][ny] < yuzhi:
                    shengzhang.append([nx, ny])
    return s, my_img, my_flag

# 代码9-9
data = area_of_gray(zhongzi[0][0], zhongzi[0][1], img_gray4.copy(), yuzhi=70)
area_plot(data)

# 代码9-10 上阈值-面积曲线的sigmoid函数拟合
# 得到了生长面积与设定阈值的相关数据，对其进行sigmoid曲线拟合，寻找合适的阈值。
def sigmoid(x, a, b, c, d):
    y = a + 1 / (b + np.exp(c - d * x))
    return y


x_data = np.arange(len(data))
y_data = data
curve = op.curve_fit(sigmoid, x_data, y_data, bounds=([-5, 0, 0, -1], [5, 0.1, 20, 1]))
a, b, c, d = curve[0]

x = np.arange(0, len(data), 0.1)
y = a + 1 / (b + np.exp(c - d * x))

# 代码9-11 根据sigmoid函数计算上阈值
from scipy.optimize import root, fsolve


# 定义sigmoid函数的导函数
def f1(x):
    return (d * np.exp(c - d * x)) / (np.exp(c - d * x) + b) ** 2


# 定义导函数与0.1的差值，用于生成方程
def f2(x):
    return f1(x) - 0.1


ans_fsolve = fsolve(f2, [25])[0]
print(ans_fsolve)
# 绘制导函数的图像
plt.plot(x, y, color='red', label='curve_fit\na={0:.2f} b={1:.2f}\nc={2:.2f} d={3:.2f}'.format(a, b, c, d))
plt.plot(x, f1(x), color='blue', label='F\'(x)')
plt.legend(bbox_to_anchor=(0, 1), loc=2, borderaxespad=0)
plt.title('sigmoid:Rail_{0},F\'(x)'.format(picture_label))
plt.savefig('sigmoid_Rail_{0}_daoshu.png'.format(picture_label), dpi=400)
plt.show()

# 代码9-12 计算上阈值的完整实现
def Calculation_of_threshold(zhongzi, img):
    data = area_of_gray(zhongzi[0], zhongzi[1], img.copy(), yuzhi=70)
    x_data = np.arange(len(data))
    y_data = data
    curve = op.curve_fit(sigmoid, x_data, y_data, bounds=([-5, 0, 0, -1], [5, 0.1, 20, 1]))
    a, b, c, d = curve[0]
    # ans=np.log((2 * np.exp(c) + 3 ** (1 / 2) * np.exp(c)) / b) / d
    f1 = lambda x: (d * np.exp(c - d * x)) / (np.exp(c - d * x) + b) ** 2 - 0.1

    ans_fsolve = fsolve(f1, [25])[0]
    return ans_fsolve


threshold_of_seed = []
for i in range(len(zhongzi)):
    threshold = Calculation_of_threshold(zhongzi[i], img=img_gray4.copy())
    threshold_of_seed.append(threshold)



# 代码9-13
img_gray5 = np.zeros_like(img_gray)
for i in range(len(zhongzi)):
    # 对每个种子都生长一遍，将生长所得区域加入结果中
    area, img, img_flag = dfs(zhongzi[i][0], zhongzi[i][1], img_gray4.copy(), yuzhi=threshold_of_seed[i])
    img_gray5 = np.where(img_flag == 1, img, img_gray5)
cv2.imshow('zhongzishengzhang:{0},img=rail_{1}'.format('ans', picture_label), img_gray5)
cv2.waitKey(0)
cv2.destroyAllWindows()













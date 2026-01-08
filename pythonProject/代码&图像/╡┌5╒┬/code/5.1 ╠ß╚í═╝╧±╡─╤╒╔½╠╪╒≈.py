# 代码5-1 颜色直方图绘制
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 彩色图像直方图
img_bgr = cv2.imread('../data/timg3.jpg')
# cv2.imshow('', img_bgr)  # 显示图像

plt.figure(figsize=(13, 4))  # 设置画布的大小
fs = 17  # 字体大小
plt.suptitle('颜色直方图', fontsize=fs)
lab = ['B', 'G', 'R']
col = ['blue', 'green', 'red']
tit = ['蓝色', '绿色', '红色']
for i in range(3):
    # 获取各颜色的直方图
    hist = cv2.calcHist([img_bgr], [i], None, [256], [0, 256])
    # 创建子图
    ax1 = plt.subplot(131 + i)
    plt.bar(x=[i for i in range(256)], height=[int(j) for j in hist], label=lab[i], color=col[i])
    ax1.set_title(tit[i], fontsize=fs)  # 子图标题
    ax1.set_xlabel('像素值', fontsize=fs)  # 子图x轴标签
    ax1.set_ylabel('数量', fontsize=fs)  # 子图y轴标签
    plt.ylim(0, 20300)  # 子图y轴刻度范围

plt.tight_layout()
# plt.savefig('../tmp/颜色直方图.png', dpi=1080)
plt.show()



# 代码5-2 绘制颜色矩的直方图
def color_moments(img, trans_hsv=False):
    if trans_hsv == True:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 颜色分割
    f, s, t = cv2.split(img)
    # 创建特征存放列表
    color_feature = []
    # 一阶
    f_mean = np.mean(f)
    s_mean = np.mean(s)
    t_mean = np.mean(t)
    color_feature.extend([f_mean, s_mean, t_mean])
    # 二阶
    f_std = np.std(f)
    s_std = np.std(s)
    t_std = np.std(t)
    color_feature.extend([f_std, s_std, t_std])
    # 三阶
    f_skewness = np.mean(abs(f - f.mean()) ** 3)
    s_skewness = np.mean(abs(s - s.mean()) ** 3)
    t_skewness = np.mean(abs(t - t.mean()) ** 3)
    f_thirdMoment = f_skewness ** (1. / 3)
    s_thirdMoment = s_skewness ** (1. / 3)
    t_thirdMoment = t_skewness ** (1. / 3)
    color_feature.extend([f_thirdMoment, s_thirdMoment, t_thirdMoment])

    return color_feature


img1 = cv2.imread('../data/leaf1.jpg')
img2 = cv2.imread('../data/leaf2.jpg')

img1 = img1[188: 238, 275: 325, :]
img2 = img2[69: 119, 108: 158, :]
# 调用函数获取颜色矩
img1_feature = color_moments(img1)
img2_feature = color_moments(img2)

x = np.arange(9)
labels = [i + j for i in ['一阶', '二阶', '三阶'] for j in ['B', 'G', 'R']]
fs = 15
plt.figure(figsize=(7, 4))  # 设置画布的大小
plt.bar(x - 0.15, img1_feature, width=0.3)
plt.bar(x + 0.15, img2_feature, width=0.3)
plt.xticks(x, labels, fontsize=fs)
plt.xlabel('各阶颜色矩', fontsize=fs)
plt.legend(['leaf1', 'leaf2'])
plt.tight_layout()
# plt.savefig('../tmp/颜色矩.png', dpi=1080)
plt.show()

# 代码5-3 计算颜色聚合向量
from skimage import measure
from collections import Counter
import pandas as pd

img = np.asarray([[22, 10, 21, 22, 15, 16],
                  [24, 21, 13, 20, 14, 17],
                  [23, 17, 38, 23, 17, 16],
                  [25, 25, 22, 14, 15, 21],
                  [27, 22, 12, 11, 21, 20],
                  [24, 21, 10, 12, 22, 23]])
# 量化
lianghua = img / 10
lianghua = lianghua.astype(np.uint8)

arr = np.zeros((3, 2))  # 量化的范围
n_data = pd.DataFrame(arr, columns=['聚合', '非聚合'])

# 划分连通区域
label_image = measure.label(lianghua)

label_image_ = label_image.reshape(36, )
list_jh = Counter(label_image_)
# {1: 15, 2: 3, 3: 12, 4: 1, 5: 5}
# 构建映射
quyu_bin = {}
for i in range(len(list_jh)):
    a = np.argwhere(label_image == i + 1)[0]
    jianming = lianghua[a[0], a[1]]
    quyu_bin[i + 1] = jianming
# {1: 2, 2: 1, 3: 1, 4: 3, 5: 2}

# 判断聚合型
juhe = []  # [{1, 3, 5}
feijuhe = []  # {2, 4}
tao = 4
for i in list_jh.keys():
    if list_jh[i] > tao:
        juhe.append(i)
    else:
        feijuhe.append(i)

# 得到结果
for i in juhe:
    n_data.loc[quyu_bin[i] - 1, ['聚合']] = n_data.loc[quyu_bin[i] - 1, ['聚合']] + list_jh[i]
for i in feijuhe:
    n_data.loc[quyu_bin[i] - 1, ['非聚合']] = n_data.loc[quyu_bin[i] - 1, ['非聚合']] + list_jh[i]
print(n_data)



# 代码5-4 绘制颜色相关图
def is_vaild(X, Y, point):  # 判断像素分布点是否超出图像范围，超出返回False
    if point[0] < 0 or point[0] >= X:
        return False
    if point[1] < 0 or point[1] >= Y:
        return False
    return True


def getNeighbors(X, Y, x, y, dist):  # 输入图片的一个像素点的位置，返回它的8邻域
    cn1 = (x + dist, y + dist)
    cn2 = (x + dist, y)
    cn3 = (x + dist, y - dist)
    cn4 = (x, y - dist)
    cn5 = (x - dist, y - dist)
    cn6 = (x - dist, y)
    cn7 = (x - dist, y + dist)
    cn8 = (x, y + dist)
    point = (cn1, cn2, cn3, cn4, cn5, cn6, cn7, cn8)
    Cn = []
    for i in point:
        if is_vaild(X, Y, i):
            Cn.append(i)
    return Cn


def corrlogram(img, dist):
    xx, yy, tt = img.shape
    cgram = np.zeros((256, 256), np.uint8)
    for x in range(xx):
        for y in range(yy):
            for t in range(tt):
                color_i = img[x, y, t]  # X的某一个通道的像素值
                neighbors_i = getNeighbors(xx, yy, x, y, dist)
            for j in neighbors_i:
                j0 = j[0]
                j1 = j[1]
                color_j = img[j0, j1, t]  # X的某一个邻域像素点的某一个通道的像素值
                cgram[color_i, color_j] += 1  # 统计像素值i核像素值j的个数
    return cgram


img = cv2.imread('../data/GW3.jpg')
crgam = corrlogram(img, 4)
plt.imshow(crgam, cmap=plt.cm.gray)
plt.savefig('../tmp/颜色相关图.png', dpi=1080)
plt.show()



# 代码5-5 切割图像并提取颜色矩特征
import os
import numpy as np
import cv2

path = '../data/images/'
filenames = os.listdir(path)
n = len(filenames)
data = np.zeros([n, 9])  # 保存数据
labels = np.zeros([n])  # 保存标签


def color_moments(img, trans_hsv=False):
    if trans_hsv == True:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 颜色分割
    f, s, t = cv2.split(img)

    # 创建特征存放列表
    color_feature = []
    # 一阶
    f_mean = np.mean(f)
    s_mean = np.mean(s)
    t_mean = np.mean(t)
    color_feature.extend([f_mean, s_mean, t_mean])
    # 二阶
    f_std = np.std(f)
    s_std = np.std(s)
    t_std = np.std(t)
    color_feature.extend([f_std, s_std, t_std])
    # 三阶
    f_skewness = np.mean(abs(f - f.mean()) ** 3)
    s_skewness = np.mean(abs(s - s.mean()) ** 3)
    t_skewness = np.mean(abs(t - t.mean()) ** 3)
    f_thirdMoment = f_skewness ** (1. / 3)
    s_thirdMoment = s_skewness ** (1. / 3)
    t_thirdMoment = t_skewness ** (1. / 3)
    color_feature.extend([f_thirdMoment, s_thirdMoment, t_thirdMoment])

    return color_feature


for i in range(n):
    img = cv2.imread(path + filenames[i])  # 图片读取
    a, b, c = img.shape  # 图片大小
    img = img[int(a / 2 - 50): int(a / 2 + 50), int(b / 2 - 50): int(b / 2 + 50), :]  # 图片切割
    # cv2.imwrite('../tmp/test/'+filenames[i], img)
    data[i] = color_moments(img)
labels[i] = filenames[i][0]

import matplotlib.pyplot as plt

for j in range(5):
    plt.plot([np.mean(data[labels == j + 1][:, i]) for i in range(9)])
x = np.arange(9)
lab = [i + j for i in ['一阶', '二阶', '三阶'] for j in ['B', 'G', 'R']]
plt.xticks(x, lab, fontsize=15)
plt.title('5类水质图像各阶颜色矩均值折线图', fontsize=15)
plt.savefig('../tmp/5类水质图像各阶颜色矩均值折线图.png', dpi=1080)

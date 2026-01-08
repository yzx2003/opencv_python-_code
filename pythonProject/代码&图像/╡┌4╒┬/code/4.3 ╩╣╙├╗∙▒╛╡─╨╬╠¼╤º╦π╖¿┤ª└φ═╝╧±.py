# 代码4-5 实现孔洞填充
import numpy as np
import cv2

img = cv2.imread('../data/hole.jpg')

# 转为灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 灰度图转二值图像
ret, thresh = cv2.threshold(gray, 50, 250, cv2.THRESH_BINARY_INV)
# 二值图像的补集
thresh_not = cv2.bitwise_not(thresh)

# 定义3*3的结构元
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))

# 构建阵列，将补集写入F
F = np.zeros(thresh.shape, np.uint8)
F[:, 0] = thresh_not[:, 0]
F[:, -1] = thresh_not[:, -1]
F[0, :] = thresh_not[0, :]
F[-1, :] = thresh_not[-1, :]

# 对F进行膨胀操作，结果与补集进行and操作
for i in range(200):
    F_dilation = cv2.dilate(F, kernel, iterations=2)
    F = cv2.bitwise_and(F_dilation, thresh_not)

# 对结果执行not运算
result = cv2.bitwise_not(F)

# 图像展示
cv2.imshow('original', img)
cv2.imshow('thresh', thresh)
cv2.imshow('result', result)

cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-6 提取几何图像的连通分量
import cv2
import numpy as np

img = cv2.imread('../data/test0.jpg')

# 先获得灰度图像再转为二值图像
gray_A = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, thresh_A = cv2.threshold(gray_A, 50, 255, cv2.THRESH_BINARY_INV)

# 获得一个A版本的复制，以及一个空白B
thresh_A_copy = thresh_A.copy()
thresh_B = np.zeros(gray_A.shape, np.uint8)

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
count = []

# 循环，至A_copy中的像素值都变为0，即，检索完毕
while thresh_A_copy.any():
    # 二值图像中大于0的像素值即为255
    Xa_copy, Ya_copy = np.where(thresh_A_copy > 0)
    # 令这个255在B中对应一下
    thresh_B[Xa_copy[0]][Ya_copy[0]] = 255

    # 连通分量算法，先膨胀再and
    for i in range(200):
        dilation_B = cv2.dilate(thresh_B, kernel, )
        thresh_B = cv2.bitwise_and(thresh_A, dilation_B)

    # 对进行完连通算法的中的255像素点去将A_copy中的对应点置0
    Xb, Yb = np.where(thresh_B > 0)
    thresh_A_copy[Xb, Yb] = 0

    # 输出提取文本结果
    count.append(len(Xb))
    if len(count) == 0:
        print('无连通分量')
    if len(count) == 1:
        print('第一个连通分量像素数为{}'.format(count[0]))
    if len(count) >= 2:
        print('第{}个连通分量像素数为{}'.format(len(count), count[-1] - count[-2]))

# 在图像上添加文本，方便分清操作相对应的图像
cv2.putText(img, 'original', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)

cv2.imshow('origin', img)
cv2.imshow('threshA_COPY', thresh_A_copy)
cv2.imshow('threshB', thresh_B)
# 保存图像至本地
cv2.imwrite('../tmp/ccc.jpg', thresh_B)

cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-7 通过convexHull函数实现凸壳运算
import cv2

# 读取图片并转至灰度模式
imagepath = '../data/4-7finger.jpg'
img = cv2.imread(imagepath, 1)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 创建副本用于展示
img1 = cv2.imread(imagepath, 1)

# 二值化，取阈值为235
ret, thresh = cv2.threshold(gray, 235, 255, cv2.THRESH_BINARY)

# 寻找图像中的轮廓
contours, hierarchy = cv2.findContours(thresh, 2, 1)

# 寻找物体的凸壳并绘制凸壳的轮廓
for cnt in contours:
    hull = cv2.convexHull(cnt)
    length = len(hull)
    # 如果凸壳点集中的点个数大于5
    if length > 5:
        # 绘制图像凸壳的轮廓
        for i in range(length):
            cv2.line(img, tuple(hull[i][0]), tuple(hull[(i + 1) % length][0]), (0, 0, 255), 2)

# 展示结果图像
cv2.imshow('origin', img1)
cv2.imshow('finger', img)

cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-8 通过自定义函数实现细化运算
import cv2


def VThin(image, array):
    # image：需要细化的图片
    # array：细化操作的映射矩阵
    h, w = image.shape
    NEXT = 1
    # 进行水平方向扫描图像。先判断每一点的左右邻居，如果都是前景像素，则该点不做处理。
    # 如果某个前景像素被删除了，则跳过它的右邻居，处理下一点。
    for i in range(h):
        for j in range(w):
            if NEXT == 0:
                NEXT = 1
            else:
                if 0 < j < w - 1:
                    M = image[i, j - 1] + image[i, j] + image[i, j + 1]
                else:
                    M = 1
                if image[i, j] == 0 and M != 0:
                    a = [0] * 9
                    for k in range(3):
                        for L in range(3):
                            if -1 < (i - 1 + k) < h and -1 < (j - 1 + L) < w and \
                                    image[i - 1 + k, j - 1 + L] == 255:
                                a[k * 3 + L] = 1
                    # 对连通区域像素值求和
                    sum = a[0] * 1 + a[1] * 2 + a[2] * 4 + a[3] * 8 + a[5] * 16 + \
                          a[6] * 32 + a[7] * 64 + a[8] * 128
                    image[i, j] = array[sum] * 255
                    if array[sum] == 1:
                        NEXT = 0

    return image


def HThin(image, array):
    # image：需要细化的图片
    # array：细化操作的映射矩阵
    h, w = image.shape
    NEXT = 1
    # 再做垂直方向扫描，方法与水平扫描相同
    for j in range(w):
        for i in range(h):
            if NEXT == 0:
                NEXT = 1
            else:
                if 0 < i < h - 1:
                    M = image[i - 1, j] + image[i, j] + image[i + 1, j]
                else:
                    M = 1
                if image[i, j] == 0 and M != 0:
                    a = [0] * 9
                    for k in range(3):
                        for L in range(3):
                            if -1 < (i - 1 + k) < h and -1 < (j - 1 + L) < w and \
                                    image[i - 1 + k, j - 1 + L] == 255:
                                a[k * 3 + L] = 1
                    # 对连通区域像素值求和
                    sum = a[0] * 1 + a[1] * 2 + a[2] * 4 + a[3] * 8 + a[5] * 16 + \
                          a[6] * 32 + a[7] * 64 + a[8] * 128
                    image[i, j] = array[sum] * 255
                    if array[sum] == 1:
                        NEXT = 0

    return image


# 定义细化操作函数
def Xihua(image, array, num=10):
    # image：需要细化的图片
    # array：细化操作的映射矩阵
    # num：初始检索变量
    iXihua = image
    for i in range(num):
        VThin(iXihua, array)
        HThin(iXihua, array)

    return iXihua


# 定义二值化函数
def Two(image):
    # image:需要细化的图片
    w, h = image.shape
    size = (w, h)
    iTwo = image
    for i in range(w):
        for j in range(h):
            if image[i, j] < 150:
                iTwo[i, j] = 0
            else:
                iTwo[i, j] = 255
    return iTwo


# 细化运算的映射数组
array = [0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, \
         1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, \
         0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, \
         1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, \
         1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, \
         0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, \
         1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, \
         0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, \
         0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, \
         1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, \
         0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, \
         1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, \
         1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, \
         1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, \
         1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, \
         1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0]

# 读取目标图像
image = cv2.imread('../data/elc.jpg', 0)
# 对图像进行二值化
iTwo = Two(image)
# 对图像进行细化操作
iThin = Xihua(iTwo, array)

# 图像结果展示
cv2.imshow('image', image)
cv2.imshow('Thin', iThin)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-9实现骨架提取运算
import os
import numpy as np
import cv2
import sys

img = cv2.imread('../data/4-9cut.jpg', 1)
im = cv2.imread('../data/4-9cut.jpg', 0)
cv2.imshow('original', img)

# 对图像进行预处理
ret, im = cv2.threshold(im, 127, 255, cv2.THRESH_BINARY)
element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))

# 生成给定形状和类型的数组
skel = np.zeros(im.shape, np.uint8)
erode = np.zeros(im.shape, np.uint8)
temp = np.zeros(im.shape, np.uint8)

i = 0
while True:
    erode = cv2.erode(im, element)
    temp = cv2.dilate(erode, element)

    # 消失的像素是skeleton的一部分
    temp = cv2.subtract(im, temp)
    # 使用函数进行与运算
    skel = cv2.bitwise_or(skel, temp)
    im = erode.copy()

    if cv2.countNonZero(im) == 0:
        break;
    i += 1

cv2.imshow('Skeleton', skel)
cv2.waitKey()
cv2.destroyAllWindows()



# 代码4-10 基于OpenCV实现图片的裁剪
import cv2

img = cv2.imread('../data/01.jpg')
print(img.shape)

# 裁剪坐标为[y0: y1, x0: x1] 配和matlab获取图片坐标
cropped = img[430: 652, 357: 812]

cv2.imshow('original', img)
cv2.imshow('image', cropped)

cv2.imwrite('../tmp/01cut.jpg', cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-11 综合使用形态学算法处理车牌图像
# 导入函数库
import numpy as np
import cv2
import sys
import os

# 读取输入图像
img = cv2.imread('../data/project.jpg')
# 裁剪坐标为[y0: y1, x0: x1] 配和matlab获取图片坐标
cut_img = img[497: 532, 302: 399]
cv2.imshow('cut_img', cut_img)

# 对图像进行预处理，最终获得二值图像
gray_img = cv2.cvtColor(cut_img, cv2.COLOR_BGR2GRAY)
# 此处自适应大津法优于固定阈值法
ret, thresh_img = cv2.threshold(gray_img, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
cv2.imshow('thresh_image', thresh_img)

# 对获得的二值图像先进行腐蚀去除噪点
kernel_1 = np.ones((2, 2), np.uint8)
erosion_img = cv2.erode(thresh_img, kernel_1, iterations=1)
# 使用namedWindow和resizeWindow的组合可以调节窗口大小
cv2.namedWindow('erosion_image', 0);
cv2.resizeWindow('erosion_image', 90, 5);
cv2.imshow('erosion_image', erosion_img)

# 定义闭操作使用的卷积核
kernel_2 = np.ones((2, 2), np.uint8)

# 对裁剪后并腐蚀后的图像进行闭操作
# 这里选却的2*2迭代2次的效果优于3*3迭代一次
close_img = cv2.morphologyEx(erosion_img, cv2.MORPH_CLOSE, kernel_2, iterations=2)
cv2.namedWindow('close_img', 0)
cv2.resizeWindow('close_img', 90, 5)
cv2.imshow('close_img', close_img)

# 使用开操作平滑图像
kernel_3 = np.ones((2, 2), np.uint8)
open_img = cv2.morphologyEx(close_img, cv2.MORPH_OPEN, kernel_2, iterations=1)
cv2.namedWindow('open_img', 0)
cv2.resizeWindow('open_img', 90, 5)
cv2.imshow('open_img', open_img)
cv2.imwrite('../tmp/open_project.jpg', open_img)

# 对图像骨架提取
element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
skel = np.zeros(open_img.shape, np.uint8)
erode = np.zeros(open_img.shape, np.uint8)
temp = np.zeros(open_img.shape, np.uint8)

i = 0
while True:
    erode = cv2.erode(open_img, element)
    temp = cv2.dilate(erode, element)
    # 消失的像素是skeleton的一部分
    temp = cv2.subtract(open_img, temp)
    skel = cv2.bitwise_or(skel, temp)
    open_img = erode.copy()

    if cv2.countNonZero(open_img) == 0:
        break;
    i += 1

cv2.namedWindow('skel_img', 0)
cv2.resizeWindow('skel_img', 90, 5)
cv2.imshow('skel_img', skel)

# 骨架提取后进行再次进行闭操作
close_img2 = cv2.morphologyEx(skel, cv2.MORPH_CLOSE, kernel_2, iterations=2)
cv2.namedWindow('close_img2', 0)
cv2.resizeWindow('close_img2', 90, 5)
cv2.imshow('close_img2', close_img2)

# 将结果图像保存到本地
# cv2.imwrite('../tmp/cut_project.jpg', cut_img)
cv2.waitKey(0)
# cv2.destroyAllWindows()可以解决crash或图片显示不出来的问题
cv2.destroyAllWindows()

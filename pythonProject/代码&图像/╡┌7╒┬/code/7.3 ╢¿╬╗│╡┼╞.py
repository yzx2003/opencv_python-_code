# 代码7-1 cvtColor函数将RGB图像转为HSV图像
import cv2
import matplotlib.pyplot as plt
import numpy as np


# OpenCV读取车牌图像
img = cv2.imread('../data/0002.jpg')
# BGR转为RGB格式
# img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# RGB转为HSV格式
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# plt画出hsv与rgb图像
plt.subplot(1, 2, 1)
plt.title('HSV')
plt.imshow(hsv)
plt.yticks([])
plt.xticks([])
plt.subplot(1, 2, 2)
plt.title('RGB')
plt.imshow(img)
plt.yticks([])
plt.xticks([])
plt.show()



# 代码7-2 inRange函数获取蓝色像素mask
# 设定蓝色空间lowerb阈值
raw_blue_min = np.array([100, 90, 80])
# 设定蓝色空间的upperb阈值
raw_blue_max = np.array([130, 255, 255])
# 获得掩模mask
mask = cv2.inRange(hsv, raw_blue_min, raw_blue_max)
# 以下代码主要是显示掩模及掩模与RGB图、HSV图相与运算后的结果，不做详细介绍，感兴趣的同学可以运行出来观看效果。
mask_3c = np.asarray([mask, mask, mask])
mask_3c = mask_3c.transpose(1, 2, 0)
reverse_mask = 255 - mask
plt.subplot(1, 3, 1)
plt.title('mask')
plt.imshow(mask, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(1, 3, 2)
plt.title('rgb&mask')
rgb_mask = cv2.bitwise_and(mask_3c, img)
plt.imshow(rgb_mask)
plt.yticks([])
plt.xticks([])
plt.subplot(1, 3, 3)
hsv_mask = cv2.bitwise_and(mask_3c, hsv)
plt.imshow(hsv_mask)
plt.yticks([])
plt.xticks([])
plt.title('hsv&mask')
plt.show()



# 代码7-3 erode函数及morphologyEx函数对mask做形态学图像处理
# 腐蚀mask避免非车牌区域干扰
erode_mask = cv2.erode(mask, kernel=(33, 33), iterations=1)
kernel = np.ones((7, 7), np.uint8)
# 对腐蚀后的mask做闭操作填充车牌像素点
close_mask = cv2.morphologyEx(erode_mask, cv2.MORPH_CLOSE, kernel)
# 进而对close_mask 开操作消除噪点
open_mask = cv2.morphologyEx(close_mask, cv2.MORPH_OPEN, kernel)

# 显示对mask形态学图像处理结果
plt.subplot(2, 2, 1)
plt.title('mask')
plt.imshow(mask, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(2, 2, 2)
plt.title('erode_mask')
plt.imshow(erode_mask, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(2, 2, 3)
plt.title('close_mask')
plt.imshow(close_mask, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(2, 2, 4)
plt.title('open_mask')
plt.imshow(open_mask, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()

# 代码7-4 利用findContours函数标志连通域
rec = list()
# 获取各连通域外接矩形
contours, _ = cv2.findContours(open_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    # 找出轮廓的左上点和右下点，由此计算它的面积和长度
    x, y, w, h = cv2.boundingRect(c)
    if w / h > 2.2:
        rec.append([x, y, x + w, y + h, w * h])
if len(rec) == 0:
    print('there are not rectangles ')
else:
    rec = sorted(rec, key=lambda _x: _x[4])
# 根据面积大小筛选连通域
rect = rec[-1][: -1]
# 对标志出的车牌连通域扩充边界以获得车牌区域外信息
rect[0], rect[1], rect[2], rect[3] = rect[0] - 5, rect[1] - 5, rect[2] + 5, rect[3] + 5
cut_img = img[rect[1]: rect[3], rect[0]: rect[2], :]
# 显示分割出粗略定位的车牌图像
plt.subplot(1, 1, 1)
plt.imshow(cut_img, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()



# 代码7-5 HoughLines函数直线检测及车牌图像倾斜矫正
import math
# 从scipy库导入ndimage模块
from scipy import ndimage

def canny_detect(img):
    thresh1, thresh2 = 60, 150
    return cv2.Canny(img, thresh1, thresh2)
# RGB转为灰度图
cut_img_gray = cv2.cvtColor(cut_img, cv2.COLOR_RGB2GRAY)
# 对灰度图做边缘检测得到车牌的边缘图像 edges
edges = canny_detect(cut_img_gray)
# 利用HoughLines对边缘图像做直线检测，计算出倾斜角后对图像做倾斜矫正
lines = cv2.HoughLines(edges, 1, np.pi / 180, 0)
for rho, theta in lines[0]:
    a = np.cos(theta)
    b = np.sin(theta)
    x0 = a * rho
    y0 = b * rho
    x1 = int(x0 + 1000 * (-b))
    y1 = int(y0 + 1000 * (a))
    x2 = int(x0 - 1000 * (-b))
    y2 = int(y0 - 1000 * (a))
# 计算检测出直线的斜率
t = float(y2 - y1) / (x2 - x1)
# 利用直线的斜率计算出倾斜夹角
rotate_angle = math.degrees(math.atan(t))
if rotate_angle > 45:
    rotate_angle = -90 + rotate_angle
elif rotate_angle < -45:
    rotate_angle = 90 + rotate_angle
rotate_img = ndimage.rotate(cut_img, rotate_angle)
# 显示倾斜矫正后效果图
plt.subplot(1, 1, 1)
plt.title('rotate_img')
plt.imshow(rotate_img, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()



# 代码7-6 粗略定位车牌图像基础上形态学图像处理精细定位车牌
# 初始化蓝色HSV空间阈值
eaxt_blue_min = np.array([100, 90, 90])
eaxt_blue_max = np.array([130, 255, 255])
# RGB转HSV
hsv_ex = cv2.cvtColor(rotate_img, cv2.COLOR_RGB2HSV)
# 利用HSV提取蓝色像素阈值
mask_ex = cv2.inRange(hsv_ex, eaxt_blue_min, eaxt_blue_max)
# 形态学图像处理
mask_ex_erode = cv2.erode(mask_ex, kernel=(15, 15), iterations=1)
mask_ex_open = cv2.morphologyEx(mask_ex_erode, cv2.MORPH_OPEN, kernel=np.ones((5, 5), np.uint8))
mask_ex_cann = cv2.Canny(mask_ex_open, 60, 150)
mask_ex = cv2.morphologyEx(mask_ex_erode, cv2.MORPH_CLOSE, kernel=np.ones((7, 7), np.uint8))
# 标志车牌连通域
rec = list()
contours, hierarchy = cv2.findContours(mask_ex, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    x, y, w, h = cv2.boundingRect(c)
    if 2.2 < w / h < 3.2:
        rec.append([x, y, x + w, y + h, w * h])
if len(rec) == 0:
    print('there are not rectangles ')
else:
    rec = sorted(rec, key=lambda _x: _x[4])
rect_mask_ex = rec[-1][: -1]
# 从粗略定位车牌图像中分割出精细定位车牌图像
cut_mask_ex = rotate_img[rect_mask_ex[1]: rect_mask_ex[3], rect_mask_ex[0]: rect_mask_ex[2], :]
# 显示精细定位车牌图像
plt.subplot(1, 1, 1)
plt.title('img')
plt.imshow(cut_mask_ex, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()



# 代码7-7 RGB精细定位车牌图像转二值图
# 精细定位车牌RGB图像转灰度图
gray_ex = cv2.cvtColor(cut_mask_ex, cv2.COLOR_RGB2GRAY)  # change here to avoid the second
# 大津法灰度图像转为二值图
ret, thresh = cv2.threshold(gray_ex, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
# 显示RGB图像、灰度图像及二值化
plt.subplot(2, 2, 1)
plt.title('Licence_plate_RGB')
plt.imshow(cut_mask_ex, cmap=plt.cm.gray)
plt.subplot(2, 2, 2)
plt.title('Licence_plate_Gray')
plt.imshow(gray_ex, cmap=plt.cm.gray)
plt.subplot(2, 2, 3)
plt.title('Licence_plate_Binary')
plt.imshow(thresh, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()



# 代码7-8 垂直投影法去除车牌图像上下左右边框过程
thresh_pad = np.pad(thresh, ((1, 1), (1, 1)), 'constant', constant_values=(0, 0))
h, w = thresh.shape
_h, _w = thresh_pad.shape
meta_kernel = np.asarray([0.2, 1, 0.2])
hori_kernel = np.tile(meta_kernel, (_w, 1)).transpose()
hori_pixel = list()
for index in range(0, h):
    hori_piece = thresh_pad[0 + index: 3 + index, :] // 255  # 归一化灰度值
    hori_res = (hori_piece * hori_kernel).sum()
    hori_pixel.append(hori_res)
ax = plt.axes([0.1, 0.38, 0.8, 0.26])
ax.set_facecolor("black")
hori_pixel = hori_pixel[:: -1]  # 取逆序，方便画图展示结果
# 显示水平方向垂直投影图像
plt.barh(range(len(hori_pixel)), hori_pixel, height=1, fc='w')
plt.yticks([])
plt.xticks([])
plt.show()
hori_pixel = [i / w * 100 for i in hori_pixel]
hori_pixel = np.asarray(hori_pixel)
candidate_index = np.where(hori_pixel < 21)[0]
hori_array = np.arange(0, h)
low_hori_standard_arr = hori_array[3: round(h * 0.25)]
high_hori_standard_arr = hori_array[-round(h * 0.25): -3]
hori_low_indexs = list(set(candidate_index).intersection(low_hori_standard_arr))
hori_high_indexs = list(set(candidate_index).intersection(high_hori_standard_arr))
hori_low_index = None
hori_high_index = None
if len(hori_low_indexs) > 0:
    hori_low_index = min(set(np.where(hori_pixel == \
                                      hori_pixel[hori_low_indexs].min())[0]).intersection(hori_low_indexs))
if len(hori_high_indexs) > 0:
    hori_high_index = min(set(np.where(hori_pixel == \
                                       hori_pixel[hori_high_indexs].min())[0]).intersection(hori_high_indexs))
de_horibox_thresh_pad = thresh_pad[hori_low_index: hori_high_index, :]
# 显示去除上下边框后的二进制车牌图像
plt.imshow(de_horibox_thresh_pad, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()

# 在去除了水平边框的基础上， 接下来去除垂直方向边框
_meta_kernel = np.asarray([0, 1, 0])
meta_kernel = np.asarray([0.2, 1, 0.2])
ver_pixel = list()
new_h, new_w = de_horibox_thresh_pad.shape  # new_w = _w, new_h < _h, （new_h + 裁切掉值） == _h,
ver_kernel = np.tile(_meta_kernel, (new_h, 1))
for index in range(0, w):
    ver_piece = de_horibox_thresh_pad[:, 0 + index: 3 + index] // 255  # 归一化灰度值
    ver_res = (ver_piece * ver_kernel).sum()
    ver_pixel.append(ver_res)
# 显示竖直方向垂直投影图像
ax = plt.axes([0.1, 0.38, 0.8, 0.26])
ax.set_facecolor('black')
plt.bar(range(len(ver_pixel)), ver_pixel, width=1, fc='w')
plt.yticks([])
plt.xticks([])
plt.show()

ver_pixel = [i / h * 50 for i in ver_pixel]
ver_pixel = np.asarray(ver_pixel)
ver_left_index = None
ver_right_index = None
ver_array = np.arange(0, w)
left_ver_standard_arr = ver_array[: round(w * 0.04)]
right_ver_standard_arr = ver_array[-round(w * 0.04):]

candidate_index = np.where(ver_pixel < 10)[0]
ver_left_indexs = list(set(candidate_index).intersection(left_ver_standard_arr))
ver_right_indexs = list(set(candidate_index).intersection(right_ver_standard_arr))

if len(ver_left_indexs) > 0:
    ver_left_index = max(ver_left_indexs)
if len(ver_right_indexs) > 0:
    ver_right_index = min(ver_right_indexs)
de_horiboxAndverbox_thresh = de_horibox_thresh_pad[:, ver_left_index: ver_right_index]
cv2.imwrite('../tmp/plate_bin.png',de_horiboxAndverbox_thresh)
# 显示去除上下左右边框后的二进制车牌图像
plt.imshow(de_horiboxAndverbox_thresh, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()

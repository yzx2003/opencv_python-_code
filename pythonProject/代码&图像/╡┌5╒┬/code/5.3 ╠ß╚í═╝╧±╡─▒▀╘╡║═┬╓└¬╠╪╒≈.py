# 代码5-9 基于OpenCV实现轮廓检测
import cv2
import numpy as np

img = cv2.imread('../data/cqc.png')
mask = np.zeros(img.shape)
# 灰度
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 阈值分割
ret, bin_img = cv2.threshold(gray_img, 0, 255, cv2.THRESH_OTSU)
# 寻找轮廓
contours, hierarchy = cv2.findContours(bin_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# 绘画轮廓
cv2.drawContours(mask, contours, -1, (0, 255, 0), 1)
cv2.imshow('', mask)



# 代码5-10 电容零件的轮廓检测
import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread('../data/capacitance.png')
a = np.zeros(img.shape)
# 轮廓检测
# 灰度
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 阈值分割
ret, bin_img = cv2.threshold(gray_img, 90, 255, cv2.THRESH_BINARY_INV)
# 寻找轮廓
contours, hierarchy = cv2.findContours(bin_img, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
# 绘画轮廓
cv2.drawContours(a, contours, -1, (0, 255, 0), 1)

cv2.imwrite('../tmp/capacitance_lunk.png', a)

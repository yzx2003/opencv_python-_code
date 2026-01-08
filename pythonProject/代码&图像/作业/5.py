import cv2
import numpy as np
import os
print("Current user: {0}".format(os.getlogin()))
import time
print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))

# 读取图像
image1 = cv2.imread('01.png', 0)
image2 = cv2.imread('2.png', 0)
image3 = cv2.imread('3.png', 0)

# 固定阈值二值化
_, binary_fixed1 = cv2.threshold(image1, 127, 255, cv2.THRESH_BINARY)
_, binary_fixed2 = cv2.threshold(image2, 127, 255, cv2.THRESH_BINARY)
_, binary_fixed3 = cv2.threshold(image3, 127, 255, cv2.THRESH_BINARY)

# 自适应阈值二值化
binary_adaptive1 = cv2.adaptiveThreshold(image1, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
binary_adaptive2 = cv2.adaptiveThreshold(image2, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
binary_adaptive3 = cv2.adaptiveThreshold(image3, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)

# OTSU阈值二值化
_, binary_otsu1 = cv2.threshold(image1, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
_, binary_otsu2 = cv2.threshold(image2, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
_, binary_otsu3 = cv2.threshold(image3, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# 显示结果
cv2.imshow('Fixed Threshold 1', binary_fixed1)
cv2.imshow('Adaptive Threshold 1', binary_adaptive1)
cv2.imshow('OTSU Threshold 1', binary_otsu1)

cv2.imshow('Fixed Threshold 2', binary_fixed2)
cv2.imshow('Adaptive Threshold 2', binary_adaptive2)
cv2.imshow('OTSU Threshold 2', binary_otsu2)

cv2.imshow('Fixed Threshold 3', binary_fixed3)
cv2.imshow('Adaptive Threshold 3', binary_adaptive3)
cv2.imshow('OTSU Threshold 3', binary_otsu3)

cv2.waitKey(0)
cv2.destroyAllWindows()

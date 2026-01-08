import cv2

# 读取图像
image_1 = cv2.imread('02.jpeg', cv2.IMREAD_GRAYSCALE)
image_2 = cv2.imread('01.jpeg', cv2.IMREAD_GRAYSCALE)

# 定义内核大
kernel_size = (9, 9)

# 定义迭代次数
iterations = 1

# 开运算
opening = cv2.morphologyEx(image_1, cv2.MORPH_OPEN, kernel_size, iterations=iterations)

# 闭运算
closing = cv2.morphologyEx(image_2, cv2.MORPH_CLOSE, kernel_size, iterations=iterations)

import os
print("Current user: {0}".format(os.getlogin()))
import time
print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))

# 显示结果
cv2.imshow('原图1', image_1)
cv2.imshow('原图2', image_2)
cv2.imshow('开', opening)
cv2.imshow('闭', closing)
cv2.waitKey(0)
cv2.destroyAllWindows()

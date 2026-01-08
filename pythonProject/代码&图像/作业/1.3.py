import os
print("Current user: {0}".format(os.getlogin()))
import time
print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))
import cv2
import numpy as np
img = cv2.imread('./01.png')
rows, cols, channel = img.shape
print('图像的大小为：\n', img.shape)
# 定义透视变换前数据点集合
pts1 = np.float32([[125, 35], [140, 59], [36, 84], [51, 108]])
# 定义变换后数据点集合
pts2 = np.float32([[70, 0], [70, 40], [0, 0], [0, 40]])
# 画出透视变换前数据点
for point in pts1:
    cv2.circle(img, (int(point[0]), int(point[1])), 2, (0, 0, 255), thickness=-1)
M = cv2.getPerspectiveTransform(pts1, pts2)  # 获取透视变换矩阵M
dst = cv2.warpPerspective(img, M, (cols, rows))  # 进行变换得到结果图像
# 画出透视变换后数据点
for point in pts2:
    cv2.circle(dst, (int(point[0]), int(point[1])), 2, (0, 255, 0), thickness=2)
cv2.imshow('face3', img)
cv2.imshow('warpAffinePlate', dst)  # 显示仿射变换后的图像
cv2.imwrite('../tmp/warpAffinePlate.jpg', dst)  # 保存仿射变换后的图像
cv2.waitKey(0)



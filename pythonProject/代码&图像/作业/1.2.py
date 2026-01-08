import cv2
import os
print("Current user: {0}".format(os.getlogin()))
import time
print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))
# 读取图像
img = cv2.imread('./01.png')
cv2.imshow('0', img)
rows = img.shape[0]
cols = img.shape[1]
M = cv2.getRotationMatrix2D((165,165), 30, 1)  # 获取旋转的变换矩阵
dst = cv2.warpAffine(img, M, (cols, rows), borderMode=cv2.BORDER_REFLECT)  # 进行变换得到结果图像

cv2.imshow('1', dst)  # 显示仿射变换后的图像
cv2.waitKey(0)
import cv2
import numpy as np

img = cv2.imread('./01.png')
rows, cols, chn = img.shape

# 使用for循环为图像添加噪声  随机选取像素点
for i in range(9000):
    x = np.random.randint(0, rows)
    y = np.random.randint(0, cols)
    img[x, y, :] = 255 #产生白色的噪点

gauss_result = cv2.GaussianBlur(img, (3, 3), 0, 0)


cv2.imshow('gauss_result', gauss_result)
import os

print("Current user: {0}".format(os.getlogin()))

import time

print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))
cv2.waitKey(0)
cv2.destroyAllWindows()
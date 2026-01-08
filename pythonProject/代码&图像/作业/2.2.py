import cv2
import numpy as np

# Laplace算子
# 常用的Laplace算子模板
# [[0, 1, 0], [1, -4, 1], [0, 1, 0]]   [[1, 1, 1], [1, -8, 1], [1, 1, 1]]
def Laplace_suanzi(img):
    r, c = img.shape
    new_image = np.zeros((r, c))
    L_sunnzi = np.array([[0, -1, 0], [-1, 4, -1], [0, -1, 0]])
    # L_sunnzi = np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]])
    for i in range(r - 2):
        for j in range(c - 2):
            new_image[i + 1, j + 1] = abs(np.sum(img[i: i + 3, j: j + 3] * L_sunnzi))
    return np.uint8(new_image)

img = cv2.imread('./01.png', cv2.IMREAD_GRAYSCALE)
cv2.imshow('image', img)
import os

print("Current user: {0}".format(os.getlogin()))

import time

print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))
# Laplace算子
out_laplace = Laplace_suanzi(img)
cv2.imshow('laplace_image', out_laplace)
cv2.waitKey(0)
cv2.destroyAllWindows()
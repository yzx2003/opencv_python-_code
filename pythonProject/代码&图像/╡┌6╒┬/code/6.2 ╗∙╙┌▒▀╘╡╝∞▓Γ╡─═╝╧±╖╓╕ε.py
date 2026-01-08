# 代码6-5 使用Sobel算子、Prewwit算子和Robert算子的边缘检测
from skimage import data, io, filters
import cv2
import matplotlib.pyplot as plt
img = cv2.imread('../data/cqc.png')
images = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges1 = filters.sobel(images)
edges2 = filters.prewitt(images)
edges3 = filters.roberts(images)
plt.imshow(edges1, cmap='gray')
plt.show()
plt.imshow(edges2, cmap='gray')
plt.show()
plt.imshow(edges3, cmap='gray')
plt.show()

# 代码6-6 使用LoG算子和DoG算子的边缘检测
import cv2

# 读取图像
img = cv2.imread('../data/cqc.png')
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 先使用高斯滤波对图像进行降噪
gaussian = cv2.GaussianBlur(gray_img, (3, 3), 0)
# 再通过拉普拉斯算子进行边缘检测
dst = cv2.Laplacian(gaussian, cv2.CV_16S, ksize=3)
LOG = cv2.convertScaleAbs(dst)
cv2.imshow("LOG",LOG)
cv2.waitKey(0)
cv2.imwrite('../tmp/LoG.jpg', LOG)

gaussian1 = cv2.GaussianBlur(gray_img, (3, 3), 0)
gaussian2 = cv2.GaussianBlur(gaussian1, (3, 3), 0)
img_DoG = gaussian1 - gaussian2
cv2.imshow("DOG",img_DoG)
cv2.waitKey(0)
cv2.imwrite('../tmp/DoG.jpg', img_DoG)



# 代码6-7 使用Canny算子的检测边缘
import cv2

img = cv2.imread('../data/cqc.png')
edges4 = cv2.Canny(img, 100, 200)
cv2.imshow("Canny",edges4)
cv2.waitKey(0)
cv2.imwrite('../tmp/canny.jpg', edges4)



# 代码6-8 基于Hough变换的QR码分割
import cv2
import numpy as np

img = cv2.imread('../data/qrcode.png')  # 读取二维码图像
threshold = np.load('../data/erweima.npy')  # 读取定位图形的外轮廓
m, n = threshold.shape
for x in range(m):
    for y in range(n):
        if (x > 500 and y > 300 and threshold[x, y] == 255):
            threshold[x, y] = 0  # 去除右下角的外轮廓
print(threshold.shape)
lines = cv2.HoughLines(threshold, 1, np.pi / 30, 10)  # 调用Hough变换函数检测直线
for i in lines[: 8]:  # 取前8条主要直线
    for r, theta in i:
        a = np.cos(theta)
        b = np.sin(theta)
        x0 = a * r
        y0 = b * r
        x1 = int(x0 + 1000 * (-b))
        y1 = int(y0 + 1000 * a)
        x2 = int(x0 - 1000 * (-b))
        y2 = int(y0 - 1000 * a)
        cv2.line(img, (x1, y1), (x2, y2), (0, 0, 0), 2)  # 将Hough变换检测出来的直线画到二维码图像中
cv2.namedWindow('result', 0)
cv2.resizeWindow('result', 732, 894)
cv2.imshow('result', img)
cv2.waitKey()

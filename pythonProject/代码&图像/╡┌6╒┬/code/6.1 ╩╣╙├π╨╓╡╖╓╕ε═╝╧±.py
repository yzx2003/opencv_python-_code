# 代码6-1 使用threshold函数进行图像阈值分割
import cv2

img = cv2.imread('../data/QRtest.jpg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # 首先要进行灰度化
thresh, img1 = cv2.threshold(img, 0, 255, cv2.THRESH_OTSU+cv2.THRESH_BINARY_INV)#128
# 第2个参数128指定了阈值的估计值，算法会进行迭代得到最优值
# 第3个参数255指定填充色，也就是在结果中满足阈值要求的像素的灰度值
# cv2.threshold的返回数有两个  第一个为最终阈值  第二个为图像矩阵
img1=cv2.resize(img1, None, fx=0.1, fy=0.1)
cv2.imshow(' ', img1)
cv2.waitKey(0)



# 代码6-2 使用adaptiveThreshold实现自适应局部阈值分割
import cv2

img = cv2.imread('../data/0068.png')
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # 灰度化
img_adaptive = cv2.adaptiveThreshold(img_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY, 5, 3)  # 使用高斯加权求和方法
cv2.imwrite('../tmp/result.jpg', img_adaptive)  # 将图片导出
cv2.imshow(' ', img_adaptive)
cv2.waitKey(0)

img_test=cv2.imread("../data/sudoku.png",cv2.IMREAD_GRAYSCALE)
img_test_bin=cv2.adaptiveThreshold(img_test,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY,155,39)
cv2.imshow("test",img_test_bin)
cv2.waitKey(0)

# 代码6-3 使用active_contour函数分割岩石区域
import numpy as np
import matplotlib.pyplot as plt
from skimage import io, color
from skimage.filters import gaussian
from skimage.segmentation import active_contour

img = io.imread('../data/347-1.jpg')
img_gray = color.rgb2gray(img)  # 灰度图像
i = 1
plt.figure(figsize=(20, 20))
max_it = 500  # 最大迭代次数
for num in [500, 1000, 2000]:  # 点的数量
    for alp in [0.015, 0.1, 0.6]:  # alpha的值，控制迭代速度
        s = np.linspace(0, 2 * np.pi, num)  # 从0到2pi里划分num个角度
        x = 1140 + 1025 * np.cos(s)  # 利用圆的公式得到初始的点的坐标
        y = 1024 + 1025 * np.sin(s)
        init = np.array([x, y]).T  # 按照一定的格式组织好数据
        # 通过高斯函数对图像进行平滑可以提高分割效果
        snake = active_contour(gaussian(img_gray, 3), init, alpha=alp, beta=10, gamma=0.001,
                               w_edge=10, max_iterations=max_it)
        plt.subplot(3, 3, i)
        plt.imshow(img)
        plt.plot(init[:, 0], init[:, 1], '--k', linewidth=3)
        plt.plot(snake[:, 0], snake[:, 1], '-k', linewidth=3)
        plt.axis('off')
        plt.title('snake:' + str(num) + ' alpha:' + str(alp) + ' max_iteration:' + str(max_it), size=10)
        i += 1



# 代码6-4 岩石样本石油成分面积占比的计算
import cv2
import numpy as np
from skimage.filters import gaussian
from skimage.segmentation import active_contour

# 第一次分割
img1 = cv2.imread('../data/347-1.jpg')  # 读取白光图像
img1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)  # 将RGB图像转换为灰度图
s = np.linspace(0, 2 * np.pi, 2000)
x = 1140 + 1025 * np.cos(s)
y = 1024 + 1025 * np.sin(s)
init = np.array([x, y]).T  # 初始化蛇
max_it = 500  # 最大迭代次数
snake = active_contour(gaussian(img1, 3), init, alpha=0.6, beta=10, gamma=0.001,
                       w_edge=10, max_iterations=max_it)  # 调用active_contour函数
snake = snake.reshape(2000, 1, 2)
snake = snake.astype(np.float32)
S1 = cv2.contourArea(snake)  # 计算岩石的面积
# 第二次分割
img2 = cv2.imread('../data/347-2.jpg')  # 读取荧光图像
hsv_img = cv2.cvtColor(img2, cv2.COLOR_BGR2HSV)  # 将RGB图像转换为HSV图像
feature_img = hsv_img[:, :, 0]  # 获取图像上的H分量
index = (feature_img < 49)  # 获取H分量小于49的位置
result_img2 = np.zeros_like(feature_img)
result_img2[index] = 255  # 获取分割含油部分的图像
S2 = (result_img2 == 255).sum()  # 计算含油部分的面积
P = S2 / S1  # 计算岩石含油面积百分含量

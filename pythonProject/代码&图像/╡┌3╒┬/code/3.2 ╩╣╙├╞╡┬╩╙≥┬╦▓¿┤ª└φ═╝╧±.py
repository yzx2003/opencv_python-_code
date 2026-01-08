# 代码3-4 由灰度图像生成傅里叶谱
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 使用cv2 读入图片
img = cv2.imread('../data/0001.jpg', 0)
# numpy中的傅立叶变化
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)
show_img = np.log(np.abs(fft_img_shift))
plt.subplot(141)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(142)
plt.imshow(show_img, cmap='gray')
plt.title('fft_img')
plt.axis('off')
plt.show()



# 代码3-5 不同截止频率半径 下理想低通滤波
import cv2
from math import sqrt
import numpy as np
import matplotlib.pyplot as plt

# 使用cv2 读入图片
img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(d, image):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            if dis <= d:
                transfor_matrix[i, j] = 1
            else:
                transfor_matrix[i, j] = 0
    return transfor_matrix


# numpy中的傅立叶变化
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)

transform_matrix_d10 = make_transform_matrix(10, fft_img_shift)
transform_matrix_d30 = make_transform_matrix(30, fft_img_shift)
transform_matrix_d60 = make_transform_matrix(60, fft_img_shift)

img_d10 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d10)))
img_d30 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d30)))
img_d60 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d60)))

plt.subplot(141)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(142)
plt.imshow(img_d10, cmap='gray')
plt.title('img_d10')
plt.axis('off')
plt.subplot(143)
plt.imshow(img_d30, cmap='gray')
plt.axis('off')
plt.title('img_d30')
plt.subplot(144)
plt.imshow(img_d60, cmap='gray')
plt.title('img_d60')
plt.axis('off')
plt.show()



# 代码3-6 实现频率域布特沃斯低通滤波
import cv2
from math import sqrt
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(d, image, n=2):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            transfor_matrix[i, j] = 1 / ((1 + (dis / d)) ** n)
    return transfor_matrix


# numpy中的傅立叶变化
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)

transform_matrix_d10 = make_transform_matrix(10, fft_img_shift)
transform_matrix_d30 = make_transform_matrix(30, fft_img_shift)
transform_matrix_d60 = make_transform_matrix(60, fft_img_shift)

img_d10 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d10)))
img_d30 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d30)))
img_d60 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d60)))

plt.subplot(141)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(142)
plt.imshow(img_d10, cmap='gray')
plt.title('img_d10')
plt.axis('off')
plt.subplot(143)
plt.imshow(img_d30, cmap='gray')
plt.axis('off')
plt.title('img_d30')
plt.subplot(144)
plt.imshow(img_d60, cmap='gray')
plt.title('img_d60')
plt.axis('off')
plt.show()



# 代码3-7 实现频率域高斯低通滤波
import cv2
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt

# 使用cv2 读入图片
img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(d, image):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            transfor_matrix[i, j] = np.exp(-(dis ** 2) / (2 * (d ** 2)))
    return transfor_matrix


# numpy中的傅立叶变化0
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)
# 看频域下效果
show_img = np.log(np.abs(fft_img_shift))

transform_matrix_d10 = make_transform_matrix(10, fft_img_shift)
transform_matrix_d30 = make_transform_matrix(30, fft_img_shift)
transform_matrix_d60 = make_transform_matrix(60, fft_img_shift)

img_d10 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d10)))
img_d30 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d30)))
img_d60 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d60)))

plt.subplot(141)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(142)
plt.imshow(img_d10, cmap='gray')
plt.title('img_d10')
plt.axis('off')
plt.subplot(143)
plt.imshow(img_d30, cmap='gray')
plt.axis('off')
plt.title('img_d30')
plt.subplot(144)
plt.imshow(img_d60, cmap='gray')
plt.title('img_d60')
plt.axis('off')
plt.show()



# 代码3-8 通过频率域理想高通滤波处理图像
import cv2
from math import sqrt
import numpy as np
import matplotlib.pyplot as plt

# 使用cv2 读入图片
img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(d, image):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            if dis <= d:
                transfor_matrix[i, j] = 0
            else:
                transfor_matrix[i, j] = 1
    return transfor_matrix


# numpy中的傅立叶变化0.
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)
print('img_shape:', img.shape)
print('fft_img_shift.shape:', fft_img_shift.shape)
# 看频域下效果
show_img = np.log(np.abs(fft_img_shift))

transform_matrix_d10 = make_transform_matrix(10, fft_img_shift)
transform_matrix_d30 = make_transform_matrix(30, fft_img_shift)
transform_matrix_d60 = make_transform_matrix(60, fft_img_shift)

img_d10 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d10)))
img_d30 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d30)))
img_d60 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d60)))

# plt.imshow(img_d60, 'gray')
# plt.show()
plt.subplot(141)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(142)
plt.imshow(img_d10, cmap='gray')
plt.title('img_d10')
plt.axis('off')
plt.subplot(143)
plt.imshow(img_d30, cmap='gray')
plt.axis('off')
plt.title('img_d30')
plt.subplot(144)
plt.imshow(img_d60, cmap='gray')
plt.title('img_d60')
plt.axis('off')
plt.show()



# 代码3-9 实现布特沃斯高通滤波器
import cv2
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt

# 使用cv2 读入图片
img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(d, image, n=2):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            transfor_matrix[i, j] = 1 / ((1 + (d / dis)) ** n)
    return transfor_matrix


# numpy中的傅立叶变化0.
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)

transform_matrix_d10 = make_transform_matrix(10, fft_img_shift)
transform_matrix_d30 = make_transform_matrix(30, fft_img_shift)
transform_matrix_d60 = make_transform_matrix(60, fft_img_shift)

img_d10 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d10)))
img_d30 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d30)))
img_d60 = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix_d60)))

plt.subplot(141)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(142)
plt.imshow(img_d10, cmap='gray')
plt.title('img_d10')
plt.axis('off')
plt.subplot(143)
plt.imshow(img_d30, cmap='gray')
plt.axis('off')
plt.title('img_d30')
plt.subplot(144)
plt.imshow(img_d60, cmap='gray')
plt.title('img_d60')
plt.axis('off')
plt.show()



# 代码3-10 实现频率域拉普拉斯滤波
import cv2
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt

# 使用cv2 读入图片
img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(image):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            transfor_matrix[i, j] = -4 * (np.pi ** 2) * dis
    return transfor_matrix


# numpy中的傅立叶变化0.
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)
transform_matrix = make_transform_matrix(fft_img_shift)
img_d = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix)))

plt.subplot(121)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(122)
plt.imshow(img_d, cmap='gray')
plt.title('img_LHPF')
plt.axis('off')
plt.show()



# 代码3-11 实现频率域同态滤波
import cv2
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt

img = cv2.imread('../data/0001.jpg', 0)


def cal_distance(point1, point2):
    dis = sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)
    return dis


def make_transform_matrix(image, h=2, l=0.5):
    transfor_matrix = np.zeros(image.shape)
    center_point = tuple(map(lambda x: (x - 1) / 2, image.shape))
    for i in range(transfor_matrix.shape[0]):
        for j in range(transfor_matrix.shape[1]):
            dis = cal_distance(center_point, (i, j))
            transfor_matrix[i, j] = (h - l) * (1 - np.exp(-dis / 1)) + l
    return transfor_matrix


# numpy中的傅立叶变化0.
fft_img = np.fft.fft2(img)
fft_img_shift = np.fft.fftshift(fft_img)
transform_matrix = make_transform_matrix(fft_img_shift)
img_d = np.abs(np.fft.ifft2(np.fft.ifftshift(fft_img_shift * transform_matrix)))

plt.subplot(121)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(122)
plt.imshow(img_d, cmap='gray')
plt.title('img_SHPF')
plt.axis('off')
plt.show()



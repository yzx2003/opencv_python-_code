# 代码3-12 车牌图像添加高斯噪声
import cv2
import random
import numpy as np
from matplotlib import pyplot as plt


def gasuss_noise(image, mean=0, var=0.001):
    image = np.array(image / 255, dtype=float)
    noise = np.random.normal(mean, var ** 0.5, image.shape)
    out = image + noise
    if out.min() < 0:
        low_clip = -1.
    else:
        low_clip = 0.
    out = np.clip(out, low_clip, 1.0)
    out = np.uint8(out * 255)
    return out


img = cv2.imread('../data/0001.jpg', 0)
img1 = gasuss_noise(img, 0.1, 0.02)

plt.subplot(121)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(122)
plt.imshow(img1, cmap='gray')
plt.title('img_gasuss_noise')
plt.axis('off')
plt.show()



# 代码3-13 车牌图像添加椒盐噪声
import cv2
from copy import copy
from numpy import *
from matplotlib import pyplot as plt


def pepper_salt_noise(src, percetage):
    NoiseImg = copy(src)
    NoiseNum = int(percetage * src.shape[0] * src.shape[1])
    for i in range(NoiseNum):
        randX = random.random_integers(0, src.shape[0] - 1)
        randY = random.random_integers(0, src.shape[1] - 1)
        if random.random_integers(0, 1) <= 0.5:
            NoiseImg[randX, randY] = 0
        else:
            NoiseImg[randX, randY] = 255
    return NoiseImg


img = cv2.imread('../data/0001.jpg', 0)
img1 = pepper_salt_noise(img, 0.2)

plt.subplot(121)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(122)
plt.imshow(img1, cmap='gray')
plt.title('img_pepper_salt_noise')
plt.axis('off')
plt.show()



# 代码3-14 对车牌图像添加椒盐噪声并使用均值滤波去噪
import cv2
from copy import copy
from numpy import *
from matplotlib import pyplot as plt


def meanBlur(img, kernel=(3, 3)):
    blur = cv2.blur(img, kernel)
    return blur


def pepper_salt_noise(src, percetage):
    NoiseImg = copy(src)
    NoiseNum = int(percetage * src.shape[0] * src.shape[1])
    for i in range(NoiseNum):
        randX = random.random_integers(0, src.shape[0] - 1)
        randY = random.random_integers(0, src.shape[1] - 1)
        if random.random_integers(0, 1) <= 0.5:
            NoiseImg[randX, randY] = 0
        else:
            NoiseImg[randX, randY] = 255
    return NoiseImg


img = cv2.imread('../data/0001.jpg', 0)
img1 = pepper_salt_noise(img, 0.2)
img1_meanBlur = meanBlur(img1)

plt.subplot(131)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(132)
plt.imshow(img1, cmap='gray')
plt.title('img_pepper_salt_noise')
plt.axis('off')
plt.subplot(133)
plt.imshow(img1_meanBlur, cmap='gray')
plt.title('img1_meanBlur')
plt.axis('off')
plt.show()



# 代码3-15 给车牌图像添加只存椒盐噪声并使用自适应中值滤波处理
import cv2
from copy import copy
import numpy as np
from numpy import *
from matplotlib import pyplot as plt


# from utils_cau import *


def AdaptProcess(src, i, j, minSize, maxSize):
    filter_size = minSize
    kernelSize = filter_size // 2
    rio = src[i - kernelSize:i + kernelSize + 1, j - kernelSize:j + kernelSize + 1]
    minPix = np.min(rio)
    maxPix = np.max(rio)
    medPix = np.median(rio)
    zxy = src[i, j]
    if (medPix > minPix) and (medPix < maxPix):
        if (zxy > minPix) and (zxy < maxPix):
            return zxy
        else:
            return medPix
    else:
        filter_size = filter_size + 2
        if filter_size <= maxSize:
            return AdaptProcess(src, i, j, filter_size, maxSize)
        else:
            return medPix


def adapt_meadian_filter(img, minsize, maxsize):
    borderSize = maxsize // 2
    src = cv2.copyMakeBorder(img, borderSize, borderSize, borderSize,
                             borderSize, cv2.BORDER_REFLECT)

    for m in range(borderSize, src.shape[0] - borderSize):
        for n in range(borderSize, src.shape[1] - borderSize):
            src[m, n] = AdaptProcess(src, m, n, minsize, maxsize)
    dst = src[borderSize:borderSize + img.shape[0], borderSize:borderSize + img.shape[1]]

    return dst


def pepper_salt_noise(src, percetage):
    NoiseImg = copy(src)
    NoiseNum = int(percetage * src.shape[0] * src.shape[1])
    for i in range(NoiseNum):
        randX = random.random_integers(0, src.shape[0] - 1)
        randY = random.random_integers(0, src.shape[1] - 1)
        if random.random_integers(0, 1) <= 0.5:
            NoiseImg[randX, randY] = 0
        else:
            NoiseImg[randX, randY] = 255
    return NoiseImg


img = cv2.imread('../data/0001.jpg', 0)
img1 = pepper_salt_noise(img, 0.2)
img1_adapt_meadian = adapt_meadian_filter(img1, 10, 50)

plt.subplot(131)
plt.imshow(img, cmap='gray')
plt.title('img')
plt.axis('off')
plt.subplot(132)
plt.imshow(img1, cmap='gray')
plt.title('img_pepper_salt_noise')
plt.axis('off')
plt.subplot(133)
plt.imshow(img1_adapt_meadian, cmap='gray')
plt.title('img1_adapt_meadian')
plt.axis('off')
plt.show()

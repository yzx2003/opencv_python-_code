# 代码3-1 使用低通滤波实现平滑图像操作
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('../data/ero.jpg')
rows, cols, chn = img.shape

# 使用for循环为图像添加噪声
for i in range(9000):
    x = np.random.randint(0, rows)
    y = np.random.randint(0, cols)
    img[x, y, :] = 255

# 新建均值滤波
# 盒式（方框）
box_result = cv2.boxFilter(img, -1, (2, 2), normalize=False)
# 中值
blur_result = cv2.medianBlur(img, 3)
# 高斯
gauss_result = cv2.GaussianBlur(img, (3, 3), 0, 0)

cv2.imshow('original', img)
cv2.imshow('box_result', box_result)
cv2.imshow('medianBlur_result', blur_result)
cv2.imshow('gauss_result', gauss_result)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码3-2 使用高通滤波实现锐化图像操作
import cv2
import numpy as np


# robert算子
def robert_suanzi(img):
    r, c = img.shape
    # r_sunnzi = [[-1, -1], [1, 1]]
    r_sunnzi = [[-1, 0], [0, 1]]
    for x in range(r):
        for y in range(c):
            if (y + 2 <= c) and (x + 2 <= r):
                imgChild = img[x: x + 2, y: y + 2]
                list_robert = r_sunnzi * imgChild
                # 求和加绝对值
                img[x, y] = abs(list_robert.sum())
    return img


# sobel算子
def sobel_suanzi(img):
    r, c = img.shape
    new_image = np.zeros((r, c))
    new_imageX = np.zeros(img.shape)
    new_imageY = np.zeros(img.shape)
    s_suanziX = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])  # X方向
    s_suanziY = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]])
    for i in range(r - 2):
        for j in range(c - 2):
            new_imageX[i + 1, j + 1] = abs(np.sum(img[i: i + 3, j: j + 3] * s_suanziX))
            new_imageY[i + 1, j + 1] = abs(np.sum(img[i: i + 3, j: j + 3] * s_suanziY))
            new_image[i + 1, j + 1] = (new_imageX[i + 1, j + 1] * new_imageX[i + 1, j + 1]
                                       + new_imageY[i + 1, j + 1] * new_imageY[i + 1, j + 1]) ** 0.5
    # return np.uint8(new_imageX)
    # return np.uint8(new_imageY)
    return np.uint8(new_image)  # 无方向算子处理的图像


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


img = cv2.imread('../data/ero.jpg', cv2.IMREAD_GRAYSCALE)
cv2.imshow('image', img)

# robers算子
out_robert = robert_suanzi(img)
cv2.imshow('robert_image', out_robert)

# sobel 算子
out_sobel = sobel_suanzi(img)
cv2.imshow('sobel_image', out_sobel)
# Laplace算子
out_laplace = Laplace_suanzi(img)
cv2.imshow('laplace_image', out_laplace)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码3-3 使用模糊集合对图像进行灰度变换
import cv2
import copy
import numpy as np


class FuzzySet:
    def __init__(self, image):
        self.thresh_dark = 28
        self.thresh_mid = 50
        self.thresh_bright = 72
        self.img_gray = image

    def _dark(self, gray_value):
        temp = 0.0
        if gray_value <= self.thresh_dark:
            temp = 1.0
        elif self.thresh_dark < gray_value <= self.thresh_mid:
            temp = (self.thresh_mid - gray_value) / (self.thresh_mid - self.thresh_dark)
        return temp

    def _gray(self, gray_value):
        temp = 0.0
        if self.thresh_dark < gray_value < self.thresh_mid:
            temp = (gray_value - self.thresh_dark) / (self.thresh_mid - self.thresh_dark)
        elif self.thresh_mid <= gray_value < self.thresh_bright:
            temp = (self.thresh_bright - gray_value) / (self.thresh_bright - self.thresh_mid)
        return temp

    def _bright(self, gray_value):
        temp = 1.0
        if gray_value <= self.thresh_mid:
            temp = 0
        elif self.thresh_mid < gray_value <= self.thresh_bright:
            temp = (gray_value - self.thresh_mid) / (self.thresh_bright - self.thresh_mid)
        return temp

    def fuzzy_set(self):
        image = copy.deepcopy(self.img_gray)
        h, w = image.shape
        for i in range(0, h):
            for j in range(0, w):
                dark = self._dark(self.img_gray[i, j])
                gray = self._gray(self.img_gray[i, j])
                bright = self._bright(self.img_gray[i, j])
                v = (0 * dark + 127 * gray + 255 * bright) / (dark + gray + bright)
                image[i, j] = v
        return image


if __name__ == '__main__':
    img = cv2.imread('../data/thresh01.jpg', flags=0)
    fuzzy = FuzzySet(img)
    f_image = fuzzy.fuzzy_set()
    mix = np.hstack((img, f_image))
    cv2.imshow('image', mix)
    cv2.waitKey()

import cv2
import numpy as np
from skimage.feature import graycomatrix, graycoprops
import os
print("Current user: {0}".format(os.getlogin()))
import time
print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))
def extract_color_feature(image_path):
    # 读取图像
    image = cv2.imread(image_path)

    # 将图像转换为HSV颜色空间
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 定义要提取的颜色范围（这里以蓝色为例）
    lower_blue = np.array([100, 50, 50])
    upper_blue = np.array([130, 255, 255])

    # 创建掩模
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # 将掩模应用到原始图像
    result = cv2.bitwise_and(image, image, mask=mask)

    # 显示结果
    cv2.imshow('Color Extraction', result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def extract_texture_feature(image_path):
    # 读取图像
    image = cv2.imread(image_path)

    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 计算灰度共生矩阵
    glcm = graycomatrix(gray, [1], [0], symmetric=True, normed=True)

    # 计算纹理特征
    contrast = graycoprops(glcm, 'contrast')
    dissimilarity = graycoprops(glcm, 'dissimilarity')
    homogeneity = graycoprops(glcm, 'homogeneity')
    energy = graycoprops(glcm, 'energy')
    correlation = graycoprops(glcm, 'correlation')

    # 输出纹理特征
    print('Contrast:', contrast)
    print('Dissimilarity:', dissimilarity)
    print('Homogeneity:', homogeneity)
    print('Energy:', energy)
    print('Correlation:', correlation)


def extract_contours(image_path):
    # 读取图像
    image = cv2.imread(image_path)

    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 使用Canny边缘检测器检测轮廓
    edges = cv2.Canny(gray, 100, 200)

    # 查找轮廓
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 绘制轮廓
    cv2.drawContours(image, contours, -1, (0, 255, 0), 2)

    # 显示结果
    cv2.imshow('Contours', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def extract_shape_feature(image_path):
    # 读取图像
    image = cv2.imread(image_path)

    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 使用阈值处理二值化图像
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    # 查找图像中的轮廓
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 遍历轮廓
    for contour in contours:
        # 进行形状逼近
        approx = cv2.approxPolyDP(contour, 0.04 * cv2.arcLength(contour, True), True)

        # 如果逼近后的形状是四边形，则绘制
        if len(approx) == 4:
            cv2.drawContours(image, [approx], 0, (0, 255, 0), 2)

    # 显示结果
    cv2.imshow('Shape Detection', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main():
    image_path = './01.png'

    # 提取颜色特征并显示
    extract_color_feature(image_path)

    # 提取纹理特征并输出
    extract_texture_feature(image_path)

    # 提取轮廓并显示
    extract_contours(image_path)

    # 提取形状特征并显示
    extract_shape_feature(image_path)


if __name__ == "__main__":
    main()

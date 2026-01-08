# 代码5-11 使用hog函数检测HOG特征
import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.feature import hog

image = cv2.imread('../data/lena.jpg', 0)
image = np.float32(image) / 255.0  # 归一化
# 提取特征
fd, hog_image = hog(image,
                    orientations=8,
                    pixels_per_cell=(16, 16),
                    cells_per_block=(1, 1),
                    visualize=True,
                    channel_axis=None)  #False multichannel=True是针对3通道彩色；
# 可视化hog特征
plt.imshow(hog_image, cmap=plt.cm.gray)
plt.axis('off')
plt.show()
plt.savefig('../tmp/hog.png', dpi=1080)



# 代码5-12 检测SIFT特征
import numpy as np
import cv2

# 使用SIFT_create()检测点特征
img = cv2.imread('../data/GW1.jpg')
sift = cv2.SIFT_create()
# 找出关键点
kp, des = sift.detectAndCompute(img, None)
# 对关键点进行绘图
ret = cv2.drawKeypoints(img, kp, img)
cv2.imshow("s",ret)
cv2.waitKey(0)
cv2.imwrite('../tmp/GW1_SITF.jpg', ret)  # 保存图像



# 代码5-13 使用基于Haar特征的人脸检测器实现人脸检测
import cv2
import numpy as np


def face(img, scaleFactor, minNeighbors):
    # 创建副本
    copy_img = img.copy()
    # 灰度化
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 级联检测器获取文件
    face_detector = cv2.CascadeClassifier('../data/haarcascade_frontalface_default.xml')
    # 在多个尺度空间上进行人脸检测
    faces = face_detector.detectMultiScale(gray, scaleFactor, minNeighbors)
    # 绘制人脸框
    for x, y, w, h in faces:
        cv2.rectangle(copy_img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    # 显示图像
    cv2.imshow('33', copy_img)
    cv2.waitKey(0)

    return copy_img


imge = cv2.imread('../data/three.jpg')  # 读取图片
face_img = face(img=imge, scaleFactor=1.025, minNeighbors=20)



# 代码5-14 检测车牌的SIFT特征并匹配
import cv2

img1 = cv2.imread('../data/plate.jpg')
img2 = cv2.imread('../data/car.jpg')

sift = cv2.SIFT_create()
# 利用sift.detectAndCompute()函数找到特征点，计算描述符；
kp1, des1 = sift.detectAndCompute(img1, None)
kp2, des2 = sift.detectAndCompute(img2, None)

# 创建匹配对象
bf = cv2.BFMatcher()
# 暴力匹配
matches = bf.match(des1, des2)
# 排序
matches = sorted(matches, key=lambda x: x.distance)
# 绘制匹配图像
img3 = cv2.drawMatches(img1, kp1, img2, kp2, matches[: 50], None, flags=2)
cv2.imwrite('../tmp/BF.jpg', img3)

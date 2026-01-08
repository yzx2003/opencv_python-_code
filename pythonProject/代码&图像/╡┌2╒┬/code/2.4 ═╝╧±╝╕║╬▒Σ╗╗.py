# 代码2-10 图像缩放
import cv2
import numpy as np

img1 = cv2.imread('../data/1.png')
img2 = cv2.imread('../data/2.png')
print('两张人脸图像的大小分别为：\n', img1.shape, '\n', img2.shape)
# 由于img1大小为250*250，img2大小为150*150，为了统一大小，设置大小为200*200
resize_down = cv2.resize(img1, (200,200), interpolation=cv2.INTER_LINEAR) 
resize_up = cv2.resize(img2, (200,200), interpolation=cv2.INTER_LINEAR)

# 保存图片
cv2.imwrite('../tmp/resize_down.jpg', resize_down) 
cv2.imwrite('../tmp/resize_up.jpg', resize_up)


# 代码2-11 图像旋转
import numpy as np
import cv2

# 读取图像
img = cv2.imread('../data/face.png')
cv2.imshow('face', img)
rows = img.shape[0]
cols = img.shape[1]
M = cv2.getRotationMatrix2D((165,165), -45, 1)  # 获取旋转的变换矩阵
dst = cv2.warpAffine(img, M, (cols, rows), borderMode=cv2.BORDER_REFLECT)  # 进行变换得到结果图像
0
cv2.imshow('warpAffineFace', dst)  # 显示仿射变换后的图像
cv2.waitKey(0)



# 代码2-12 图像透视对齐
import numpy as np
import cv2

img = cv2.imread('../data/3.png')
rows, cols, channel = img.shape

# 定义透视变换前数据点集合
pts1 = np.float32([[82, 122], [132, 112], [97, 170], [138, 169]])
# 定义变换后数据点集合
pts2 = np.float32([[82, 122], [132, 117], [95, 168], [136, 163]])

# 画出透视变换前数据点
for point in pts1:
    cv2.circle(img, (int(point[0]), int(point[1])), 2, (0, 0, 255), thickness=-1)

M = cv2.getPerspectiveTransform(pts1, pts2)  # 获取透视变换矩阵M
dst = cv2.warpPerspective(img, M, (cols, rows))  # 进行变换得到结果图像

# 画出透视变换后数据点
for point in pts2:
    cv2.circle(dst, (int(point[0]), int(point[1])), 2, (0, 255, 0), thickness=2)

cv2.imshow('face3', img)
cv2.imshow('warpAffinePlate', dst)  # 显示仿射变换后的图像
cv2.imwrite('../tmp/warpAffinePlate.jpg', dst)  # 保存仿射变换后的图像
cv2.waitKey(0)




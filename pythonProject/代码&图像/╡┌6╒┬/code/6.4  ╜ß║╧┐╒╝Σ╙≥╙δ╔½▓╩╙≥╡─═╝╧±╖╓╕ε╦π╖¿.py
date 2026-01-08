# 代码6-10 使用SLIC算法分割图像
import cv2
import numpy as np

img = cv2.imread('../data/pic.png')
# 初始化slic项，超像素平均尺寸20（默认为10），平滑因子10
slic = cv2.ximgproc.createSuperpixelSLIC(img, region_size=20, ruler=10.0)
slic.iterate(10)  # 迭代次数，越大效果越好
mask_slic = slic.getLabelContourMask()  # 获取Mask，超像素边缘Mask==1
label_slic = slic.getLabels()  # 获取超像素标签
number_slic = slic.getNumberOfSuperpixels()  # 获取超像素数目
mask_inv_slic = cv2.bitwise_not(mask_slic)
img_slic = cv2.bitwise_and(img, img, mask=mask_inv_slic)  # 在原图上绘制超像素边界
cv2.imshow('img_slic', img_slic)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码6-11 使用quickshift函数分割图像
import cv2
from skimage.segmentation import quickshift
from skimage.segmentation import mark_boundaries

img = cv2.imread('../data/35.png')
max_dist = 500
ratio = 0.0015
kernel_size = 15
segments_quick = quickshift(img, kernel_size=kernel_size,
                            max_dist=max_dist, ratio=ratio, convert2lab=True)
result_img = mark_boundaries(img, segments_quick, color=(0, 0, 0))
cv2.imwrite('../tmp/result.png', result_img * 255)
cv2.waitKey(0)
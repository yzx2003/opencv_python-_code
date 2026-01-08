# 代码2-8 将RGB空间的人脸图像转换为灰度空间
import cv2

img = cv2.imread('../data/baby_GT.bmp')
img_1 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow('input_image', img)
cv2.imshow('gray_image', img_1)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码2-9 将RGB空间转换为HSV空间
import cv2

img = cv2.imread('../data/baby_GT.bmp')
img_1 = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow('input_image', img)
cv2.imshow('hsv_image', img_1)
cv2.waitKey(0)
cv2.destroyAllWindows()





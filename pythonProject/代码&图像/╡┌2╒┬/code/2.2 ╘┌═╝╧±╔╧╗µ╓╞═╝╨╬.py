# 代码2-3 在图像上绘制直线
import cv2

img = cv2.imread('../data/baby_GT.bmp')
cv2.line(img, (0, 0), (511, 511), (155, 155, 155), 5)
cv2.namedWindow('input_image', cv2.WINDOW_AUTOSIZE)
cv2.imshow('input_image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码2-4 在图像上绘制圆
import cv2

img = cv2.imread('../data/baby_GT.bmp')
cv2.circle(img, (200, 300), 50, (55, 255, 155), 8)
cv2.namedWindow('input_image', cv2.WINDOW_AUTOSIZE)
cv2.imshow('input_image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码2-5 在图像上绘制矩形
import cv2

img = cv2.imread('../data/baby_GT.bmp')
cv2.rectangle(img, (20, 20), (400, 400), (255, 55, 155), 5)
cv2.namedWindow('input_image', cv2.WINDOW_AUTOSIZE)
cv2.imshow('input_image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码2-6 在图像上添加文本
import cv2

img = cv2.imread('../data/baby_GT.bmp')
cv2.putText(img, 'hello image!', (10, 255), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (0, 0, 255), 2)
cv2.namedWindow('input_image', cv2.WINDOW_AUTOSIZE)
cv2.imshow('input_image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码2-7 添加图像中人脸区域的标注和标签
import cv2

img = cv2.imread('../data/baby_GT.bmp')
cv2.rectangle(img, (60, 90), (420, 450), (255, 55, 155), 5)  # 矩形框位置
# 添加标记信息
cv2.putText(img, 'baby face', (60, 90), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (0, 0, 255), 2) 
cv2.namedWindow('input_image', cv2.WINDOW_AUTOSIZE)
cv2.imshow('input_image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()




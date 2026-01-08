# 代码4-1 通过erode函数实现图像腐蚀
import cv2
import numpy as np

# 读取数据
img = cv2.imread('../data/ero.jpg', 1)

# 定义一个卷积核
kernel = np.ones((3, 3), np.uint8)

# 进行腐蚀操作（输入图像，卷积核，腐蚀次数）
erosion = cv2.erode(img, kernel, iterations=1)

# 在图像上添加文本，方便分清每个操作相对应的图像
cv2.putText(img, 'original', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)
cv2.putText(erosion, 'erosion', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)

# 将源图像和腐蚀操作的图像放在同一个窗口显示
glay = np.hstack((img, erosion))

cv2.imshow('glay', glay)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-2 通过dilate函数实现图像腐蚀
import cv2
import numpy as np

pic = '../data/01.jpg'
src = cv2.imread(pic, cv2.IMREAD_UNCHANGED)

kernel = np.ones((5, 5), np.uint8)
# 第三个参数，膨胀次数默认（省参）为1
dst = cv2.dilate(src, kernel)

# 在图像上添加文本，方便分清每个操作相对应的图像
cv2.putText(src, 'src', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)
cv2.putText(dst, 'dst', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)

cv2.imshow('origin', src)
cv2.imshow('dst', dst)

cv2.waitKey(0)
cv2.destroyAllWindows()

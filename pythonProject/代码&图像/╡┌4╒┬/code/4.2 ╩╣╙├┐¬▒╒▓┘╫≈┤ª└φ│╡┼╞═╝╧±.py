# 代码4-3 通过morphologyEx函数实现对图像开操作
import cv2
import numpy as np

img = cv2.imread('../data/01.jpg', 1)
kernel = np.ones((3, 3), np.uint8)

# 开操作
mor = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)

# 在图像上添加文本，方便分清每个操作相对应的图像
cv2.putText(img, 'original', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)
cv2.putText(mor, 'mor', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)

cv2.imshow('origin', img)
cv2.imshow('mor', mor)

cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码4-4 通过morphologyEx函数实现对图像闭操作
import cv2
import numpy as np

img = cv2.imread('../data/iclose.jpg', 1)
kernel = np.ones((3, 3), np.uint8)

# 闭操作
clo = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations=1)

# 在图像上添加文本，方便分清每个操作相对应的图像
cv2.putText(img, 'original', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)
cv2.putText(clo, 'close', (150, 230), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2, 8)

cv2.imshow('origin', img)
cv2.imshow('clo', clo)
# imwirte可以实现选择运算结果保存到到本地
cv2.imwrite('../tmp/close.jpg', clo)
cv2.waitKey(0)
cv2.destroyAllWindows()

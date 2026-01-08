import cv2

import os
print("Current user: {0}".format(os.getlogin()))
import time
print("Current time: {0}".format(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))))

img = cv2.imread('./01.png')
img_1 = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow('input_image', img)
cv2.imshow('hsv_image', img_1)
cv2.waitKey(0)
cv2.destroyAllWindows()

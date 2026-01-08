import cv2
from matplotlib import pyplot as plt
import numpy as np

img = cv2.imread('/home/y/PycharmProjects/pythonProject/代码&图像/作业/bake.png',cv2.IMREAD_COLOR)
X=680
Y=480
W=1300
H=608
img_roi= img[Y:(Y+H),X:(X+W)]
cv2.imshow('1',img_roi)
cv2.waitKey(0)
img_hsv=cv2.cvtColor(img_roi,cv2.COLOR_BGR2HSV)
H,S,V=cv2.split(img_hsv)
V_eq=cv2.equalizeHist(V)
img_hsv_eq=cv2.merge([H,S,V_eq])
lower_hsv1=np.array([0,43,46],dtype="uint8")
upper_hsv1=np.array([10,255,255],dtype="uint8")
lower_hsv2=np.array([156,43,46],dtype="uint8")
upper_hsv2=np.array([180,255,255],dtype="uint8")
img_red_reginon1 = cv2.inRange(img_hsv_eq,lower_hsv1,upper_hsv1)
img_red_reginon2 = cv2.inRange(img_hsv_eq,lower_hsv2,upper_hsv2)
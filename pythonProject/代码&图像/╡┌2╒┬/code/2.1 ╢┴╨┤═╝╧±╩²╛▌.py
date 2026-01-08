# 代码2-1读取与显示图像
import cv2  # 导入模块

src =cv2.imread('../data/baby_GT.bmp')  # 读入图像
cv2.imshow('input_image', src)  # 显示图像
cv2.waitKey(0)  # 等待按键
cv2.destroyAllWindows()



# 代码2-2 图像保存
import cv2  # 导入模块

src =cv2.imread('../data/baby_GT.bmp')  # 读入图像
cv2.imwrite('../tmp/input_image.jpg', src)  # 保存图像




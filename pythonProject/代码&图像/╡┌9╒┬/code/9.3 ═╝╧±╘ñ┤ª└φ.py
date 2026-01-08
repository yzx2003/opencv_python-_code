# 代码9-1 轨面图像的预处理
import cv2
import numpy as np  # 导入需要用到的库
from scipy import optimize as op

picture_label = 5  # 指定要读取的图片的标签
mask_path = '../data/GroundTruth/rail_' + str(picture_label) + '.jpg'
Rail_surface_image_path = '../data/Rail_surface_images/rail_' + str(picture_label) + '.jpg'
img = cv2.imread(Rail_surface_image_path)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 读取数据并灰度化，注意虽然图像是灰度图像，但仍使用RGB三通道格式来保存，为了后续处理的方便，在此使用cvtColor函数将图像转化为单通道格式
img_gray = img_gray.T  # 转置图像矩阵，使图像由纵向变为横向



# 代码9-2 去除不均匀光照
img_gray2 = img_gray.copy()
for i in range(img_gray.shape[0]):
    t = np.median(img_gray[i])  # 计算该行的灰度中值，作为背景的评价标准
    for j in range(img_gray.shape[1]):
        if img_gray2[i][j] > 30 and img_gray2[i][j] > t - 50:
            img_gray2[i][j] = 255
# 背景像素点的值>30
# 以及略比中值减去50白的像素点的像素值设为255
cv2.imshow('', img_gray2)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码9-3 基于连通性分析去除黑边
img_gray3 = img_gray2.copy()


# 种子生长算法，将连通区域变白
def dfs(i, j, my_img, yuzhi=255):
    img = my_img.copy()
    N = len(img)
    M = len(img[0])
    img_flag = np.zeros_like(img)  # 记录点的使用
    shengzhang = []
    area = 1
    shengzhang.append([i, j])  # 记录种子点的位置

    while len(shengzhang) > 0:
        img[shengzhang[-1][0]][shengzhang[-1][1]] = 255
        img_flag[shengzhang[-1][0]][shengzhang[-1][1]] = 1
        # 种子点使用后将其像素值变为255
        # 并在img_flag记录信息
        x = shengzhang[-1][0]
        y = shengzhang[-1][1]
        shengzhang.pop()
        # 种子点使用完成，弹出种子点
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx = x + dx
                ny = y + dy
                # 使用8连通的方法填充像素点
                if 0 <= nx < N and 0 <= ny < M and img[nx][ny] < yuzhi:
                    # 将非纯白像素变为白色
                    area = area + 1
                    shengzhang.append([nx, ny])
    return area, img, img_flag


for i in list(range(img_gray.shape[0])[: 10]) + list(range(img_gray.shape[0])[-10:]):
    for j in range(img_gray.shape[1]):
        _, img_gray3, _ = dfs(i, j, img_gray3)



# 代码9-4 去除微小连通区域
# 去除微小连通区域
img_gray4 = img_gray3.copy()
min_area = 100
img_flag = np.zeros_like(img_gray)
label = 0  # 连通区域数量
for i in range(len(img_gray)):
    for j in range(len(img_gray[0])):
        if img_gray4[i][j] != 255 and img_flag[i][j] == 0:
            area, new_img, new_img_flag = dfs(i, j, img_gray4)  # 计算当前连通区域面积
            if area > min_area:  # 判断是否满足最小面积要求
                label = label + 1
                print(label)
                # 添加当前连通区域至连通区域标记，标记值为该连通区域编号
                img_flag = np.where(new_img_flag != 0, label, img_flag)
            else:
                print('area:{0}'.format(area))  # 显示连通区域的面积
                img_gray4 = new_img

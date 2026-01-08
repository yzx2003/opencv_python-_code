# 代码6-9 使用区域生长算法分割出心形图像
import cv2
import numpy as np


def regionGrow(img, seeds, avg_seed, thresh):
    ''' 进行区域生长'''
    m, n = img.shape
    result_img = np.zeros_like(img)  # 定义保存结果图像的变量
    connection = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (0, -1), (1, -1), (1, 0), (1, 1)]  # 定义种子点的邻域
    while (len(seeds) != 0):  # 只要种子向量不为空，就一直在生长
        pt = seeds.pop()
        result_img[pt[0], pt[1]] = 255
        for i in range(8):  # 迭代8连通邻域的所有像素
            x = pt[0] + connection[i][0]
            y = pt[1] + connection[i][1]
            if x < 0 or y < 0 or x >= m or y >= n:  # 判断是否超出了图像边界
                continue
            # 判断是否满足相似性准则
            if (abs(int(img[x, y]) - int(avg_seed)) < thresh and result_img[x, y] == 0):
                result_img[x, y] = 255  # 标记满足要求的像素点
                seeds.add((x, y))  # 将像素点加到种子向量中
    result_img = result_img.astype('uint8')
    return result_img


img = cv2.imread('../data/38.png')
cv2.imshow("img",img)
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
m, n = gray_img.shape
seed_set = set()
seed_set.add((m // 2, n // 2))
sum_seed = 0
for item in seed_set:
    sum_seed += gray_img[item[0], item[1]]
avg_seed = round(sum_seed / len(seed_set))
result_img = regionGrow(gray_img, seed_set, avg_seed, 10)
index = (result_img == 0)
img[index] = 0
cv2.imwrite('../tmp/love_result.png', img)
cv2.imshow("love",img)
cv2.waitKey(0)
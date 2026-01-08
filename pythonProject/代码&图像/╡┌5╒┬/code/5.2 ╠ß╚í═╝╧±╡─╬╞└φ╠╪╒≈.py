# 代码5-6 计算灰度共生矩阵和特征
import cv2
import numpy as np
from skimage.feature import greycomatrix, greycoprops

img = cv2.imread('../data/GW3.jpg', cv2.IMREAD_GRAYSCALE)
# 灰度共生矩阵
glcm = greycomatrix(img, [1], [0], 256, symmetric=True, normed=True)

# 灰度纹理特征统计
prop = ['contrast', 'dissimilarity', 'homogeneity', 'energy', 'correlation', 'ASM']
temp = [greycoprops(glcm, i) for i in prop]



# 代码5-7 使用原始LBP提取图像特征
def lbp(src):
    height, width = src.shape[: 2]
    dst = np.zeros((height, width), dtype=np.uint8)

    lbp_value = np.zeros((1, 8), dtype=np.uint8)
    neighbours = np.zeros((1, 8), dtype=np.uint8)
    for row in range(1, height - 1):
        for col in range(1, width - 1):
            center = src[row, col]

            neighbours[0, 0] = src[row - 1, col - 1]
            neighbours[0, 1] = src[row - 1, col]
            neighbours[0, 2] = src[row - 1, col + 1]
            neighbours[0, 3] = src[row, col + 1]
            neighbours[0, 4] = src[row + 1, col + 1]
            neighbours[0, 5] = src[row + 1, col]
            neighbours[0, 6] = src[row + 1, col - 1]
            neighbours[0, 7] = src[row, col - 1]

            for i in range(8):
                if neighbours[0, i] > center:
                    lbp_value[0, i] = 1
                else:
                    lbp_value[0, i] = 0

            # 转成二进制数
            lbp = lbp_value[0, 0] * 1 + lbp_value[0, 1] * 2 + lbp_value[0, 2] * 4 + lbp_value[0, 3] * 8 \
                  + lbp_value[0, 4] * 16 + lbp_value[0, 5] * 32 \
                  + lbp_value[0, 6] * 64 + lbp_value[0, 7] * 128
            dst[row, col] = lbp
    return dst


img1 = cv2.imread('../data/lena.jpg', cv2.IMREAD_GRAYSCALE)
lbp_1 = lbp(img1)
cv2.imwrite('../tmp/LBP.jpg', lbp_1)



# 代码5-8 提取纹理特征并计算相关矩阵
import cv2
import numpy as np
import pandas as pd
from skimage.feature import greycomatrix, greycoprops


def GLCM(s):
    img = cv2.imread(s, cv2.IMREAD_GRAYSCALE)
    # 灰度共生矩阵
    glcm = greycomatrix(img, [1], [0], 256, symmetric=True, normed=True)

    # 灰度纹理特征统计
    prop = ['contrast', 'dissimilarity', 'homogeneity', 'energy', 'correlation', 'ASM']
    temp = [greycoprops(glcm, i) for i in prop]
    return [round(float(i), 4) for i in temp]


fil_name = ['../data/' + i + '.png' for i in ['1', '2', '3', '4']]
unstrtf_lst = [GLCM(i) for i in fil_name]

column_lst = ['a', 'b', 'c', 'd']

# 计算列表两两间的相关系数
data_dict = {}  # 创建数据字典，为生成Dataframe做准备
for col, gf_lst in zip(column_lst, unstrtf_lst):
    data_dict[col] = gf_lst

unstrtf_df = pd.DataFrame(data_dict)
cor1 = unstrtf_df.corr()  # 计算相关系数，得到一个矩阵
print(cor1)

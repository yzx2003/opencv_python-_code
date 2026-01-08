# 代码 8-1 定义灰度化函数
def Grayscale(img):
    B = img[:, :, 0].copy()  # 由于图像读入之后通道为BGR的，对每个通道进行复制
    G = img[:, :, 1].copy()
    R = img[:, :, 2].copy()
    Y = 0.2126 * R + 0.7152 * G + 0.0722 * B  # 灰度化公式
    Y = Y.astype(np.uint8)
    return Y



# 代码 8-2 使用cvtColor函数进行彩色图像灰度化
import cv2
import numpy as np

img = cv2.imread('../data/Qrcode.jpg')  # 读取当前路径下的文件
img_grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 由于图片读取进来的格式是BGR的，所以应该调用BGR转Gray
cv2.imshow(' ', img)  # 展示img图片
cv2.waitKey(0)  # 按任意键退出窗口
cv2.imshow(' ', img_grey)  # 展示灰度化后的图片
cv2.waitKey(0)



# 代码 8-3 中值滤波函数
def median_filter(img, K_size=3):
    H, W = img.shape
    # 对图像进行边缘扩充，以便可以处理图像原图像边缘处的像素点
    pad = K_size // 2
    out = np.zeros((H + pad * 2, W + pad * 2), dtype=np.uint8)
    out[pad: pad + H, pad: pad + W] = img.copy()
    tmp = out.copy()
    # 遍历每个像素点，对其进行中值滤波
    for y in range(H):
        for x in range(W):
            out[pad + y, pad + x] = np.median(tmp[y: y + K_size, x: x + K_size])  # 方形邻域内的中值
    out = out[pad: pad + H, pad: pad + W]
    return out



# 代码 8-4 对QR码图像进行中值滤波
median_image = cv2.medianBlur(img_grey.copy(), 5)
cv2.imshow('median_image', median_image)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码 8-5 自适应中值滤波
# median_process
def median_process(y, x, img, Min_size, Max_size):
    H, W = img.shape
    K_size = Min_size

    pad = K_size // 2
    out = np.zeros((H + pad * 2, W + pad * 2), dtype=np.uint8)
    out[pad: pad + H, pad: pad + W] = img.copy()


    # 层次A
    if np.min(out[y: y + K_size, x: x + K_size]) < np.median(out[y: y + K_size, x: x + K_size]) <  np.max(out[y: y + K_size, x: x + K_size]):
        # 层次B
        if np.min(out[y: y + K_size, x: x + K_size]) < out[pad + y, pad + x] < np.max(out[y: y + K_size, x: x + K_size]):
            return out[pad + y, pad + x]
        else:
            return np.median(out[y: y + K_size, x: x + K_size])
    else:
        K_size += 2
        if K_size > Max_size:
            return np.median(out[y: y + K_size - 2, x: x + K_size - 2])
        else:
            return median_process(y, x, img, K_size, Max_size)  # 递归处理下一尺寸


# Adaptive Median filter
def adaptive_median_filter(img, Min_size, Max_size):
    H, W = img.shape
    # 遍历图像的每一个像素点，对其进行自适应中值滤波
    out = img.copy()
    for y in range(H):
        for x in range(W):
            out[y, x] = median_process(y, x, img, Min_size, Max_size)
    return out



# 代码 8-6 使用大津法进行灰度图像二值化
import cv2
import numpy as np

img = cv2.imread('../data/Qrcode.jpg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # 首先要进行灰度化
thresh, img1 = cv2.threshold(img, 128, 255, cv2.THRESH_OTSU)
# cv2.threshold的返回数有两个，第一个为阈值，第二个为图像矩阵
cv2.imshow(' ', img1)
cv2.waitKey(0)



# 代码 8-7 使用自适应阈值进行二值化
kuan = 151  # 自适应阈值的窗口长度，为奇数
thresh = cv2.adaptiveThreshold(median_image.copy(), 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                               cv2.THRESH_BINARY, kuan, 2)
cv2.imshow(' adaptiveThreshold_image ', thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码 8-8 第二次中值滤波
# 对自适应阈值的图像进行第二次中值滤波
median_image2 = cv2.medianBlur(thresh.copy(), 5)
cv2.imshow('median_image2', median_image2)
cv2.waitKey(0)
cv2.destroyAllWindows()




#8.4
# 代码 8-9 调用findContours函数
contours, hierarchy = cv2.findContours(median_image2, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
hierarchy = hierarchy[0]
mask = np.ones(median_image2.shape)
cv2.drawContours(mask, contours, -1, (0, 0, 0), 1)
cv2.imshow('contours', mask)
cv2.waitKey(0)
# 代码 8-10 检测轮廓嵌套关系
dw_kuai = []
c_max = 0
for i in range(len(contours)):  # 遍历所有轮廓，检测第i个轮廓内包含几层轮廓
    k = i  # 初始化变量k为i，后面使用k来检测该轮廓是否有包含其他轮廓
    c = 0

    while hierarchy[k][2] != -1:
        k = hierarchy[k][2]  # 如果轮廓k包含有轮廓在内，则将内部轮廓编号传给k
        c += 1

    if hierarchy[k][2] != -1:  # 双重保险，防止出bug
        c += 1
    # 如果包含3层轮廓，那这第i个轮廓就是QR码的定位块，这里是检查外层轮廓的子轮廓，所以判断是否有两层轮廓
    if c >= 2:
        dw_kuai.append(i)
    c_max = max(c, c_max)

print(dw_kuai)
print(c_max)
mask = np.ones(median_image2.shape)
for q in dw_kuai:
    cv2.drawContours(mask, contours, q, (0, 0, 0), 2)
cv2.imshow('contours[139, 150, 242, 253]', mask)
cv2.waitKey(0)
# 代码 8-11 线扫描算法
# 线扫描法，检测后面得到的轮廓是否满足线性关系
dw_point = []
saomiao = thresh.copy()
H, W = img.shape
for i in range(H):
    duan = []  # 按行扫描，使用一个列表存储遍历时得到的黑白线段长短
    k = 0
    for j in range(W):
        if j == 0:
            k += 1
            continue

        if saomiao[i, j] == saomiao[i, j - 1]:
            k += 1
            continue
        else:
            if k != 0:
                duan.append(k)
                k = 0

            l = len(duan)
            if l >= 5:
                [a1, a2, a3, a4, a5] = [duan[l - 1], duan[l - 2], duan[l - 3], duan[l - 4], duan[l - 5]]
                s = a1 + a2 + a3 + a4 + a5

                if (abs(s / a1 - 7) < 1 and abs(s / a2 - 7) < 1 and abs(s / a3 - 7 / 3) < 1 and
                        abs(s / a4 - 7) < 1 and abs(s / a5 - 7) < 1):
                    dw_point.append([i, j - s / 2])
print(len(dw_point))

# 代码 8-12 筛选出定位块轮廓
dw_kuai2 = []
for i in range(len(dw_point)):
    for j in range(len(dw_kuai)):
        if cv2.pointPolygonTest(contours[dw_kuai[j]], tuple(dw_point[i]), False):
            if dw_kuai[j] not in dw_kuai2:
                dw_kuai2.append(dw_kuai[j])
print(dw_kuai2)


#8.5
# 代码 8-13 读取定位块轮廓编号
A = dw_kuai2[0]
B = dw_kuai2[1]
C = dw_kuai2[2]
print(A, B, C)



# 代码 8-14计算两点距离的函数cv_distance
def cv_distance(P1, P2):
    return np.sqrt(np.power(abs(P1[0] - P2[0]), 2) + np.power(abs(P1[1] - P2[1]), 2))



# 代码 8-15计算点到直线距离的函数cv_lineEquation
def cv_lineEquation(L, M, J):
    a = -((M[1] - L[1]) / (M[0] - L[0]))
    b = 1.0
    c = (((M[1] - L[1]) / (M[0] - L[0])) * L[0]) - L[1]
    pdist = (a * J[0] + (b * J[1]) + c) / np.sqrt((a * a) + (b * b))
    return pdist



# 代码 8-16 计算直线斜率的函数cv_lineSlope
def cv_lineSlope(L, M):
    dx = M[0] - L[0]
    dy = M[1] - L[1]

    if dx != 0:  # 用于防止除0
        return (dy / dx), 1
    else:
        return 0.0, 0



# 代码 8-17 计算每个定位块轮廓的中心
# 计算每个定位块轮廓的中心
moments = []
mc = []
for i in range(len(contours)):
    moments.append(cv2.moments(contours[i]))
    if moments[i]['m00'] == 0:
        mc.append([0, 0])
    else:
        mc.append([moments[i]['m10'] / moments[i]['m00'], moments[i]['m01'] / moments[i]['m00']])



# 代码 8-18 判断定位块位置
if len(dw_kuai2) >= 3:  # 在找到3个定位点的前提下进行判断
    AB = cv_distance(mc[A], mc[B])  # 算出两个定位块中心的距离，用AB表示A、B间的距离
    BC = cv_distance(mc[B], mc[C])
    CA = cv_distance(mc[C], mc[A])

    if max(AB, BC, CA) == AB:
        outlier = C  # 不在最长边上的点是左上角点，记为outlier
        median1 = A  # 连线最长的两个点是右上和左下角的候选，使用median1和 median2表示
        median2 = B

    elif max(AB, BC, CA) == CA:  # 与前面的if类似
        outlier = B
        median1 = A
        median2 = C

    else:
        outlier = A
        median1 = B
        median2 = C

    top = outlier  # 将不在最长边上的点记为top
    dist = cv_lineEquation(mc[median1], mc[median2], mc[outlier])  # 计算左上角点到对角线的距离

    [align, slope] = cv_lineSlope(mc[median1], mc[median2])  # 计算对角线的斜率
    print('slope:', slope)

    if slope < 0 and dist < 0:  # 最长线存在斜率且小于0，上在最长线下方
        bottom = median1
        right = median2
        orientation = 'north'
    elif slope > 0 and dist < 0:
        right = median1
        bottom = median2
        orientation = 'east'
    elif slope < 0 and dist > 0:
        right = median1
        bottom = median2
        orientation = 'south'
    elif slope > 0 and dist > 0:
        bottom = median1
        right = median2
        orientation = 'west'



# 代码 8-19 计算轮廓顶点的函数cv_updateCorner
def cv_updateCorner(P, ref, baseline, corner):
    temp_dist = cv_distance(P, ref)

    if temp_dist > baseline:
        return temp_dist, P
    else:
        return baseline, corner



# 代码 8-20 计算定位块轮廓四个顶点的函数cv_getVertices
def cv_getVertices(contours, c_id, slope):  # 返回一个列表，里面是四个顶点
    box = cv2.boundingRect(contours[c_id])  # 返回4个值，分别是矩形左下点的横、纵坐标、宽、高
    A = [box[0], box[1] + box[3]]
    B = [box[0] + box[2], box[1] + box[3]]
    C = [box[0] + box[2], box[1]]
    D = [box[0], box[1]]  # 标记矩形四个顶点，A是左上，B是右上，C是右下，D是左下
    W = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2]  # AWB
    X = [(C[0] + B[0]) / 2, (C[1] + B[1]) / 2]  # Z X
    Y = [(C[0] + D[0]) / 2, (C[1] + D[1]) / 2]  # DYC
    Z = [(A[0] + D[0]) / 2, (A[1] + D[1]) / 2]  # 位置关系如上注释
    dmax = [0, 0, 0, 0]
    M0 = [0, 0]
    M1 = [0, 0]
    M2 = [0, 0]
    M3 = [0, 0]

    half = [(A[0] + C[0]) / 2, (A[1] + C[1]) / 2]  # 中点
    for i in range(len(contours[c_id])):
        if contours[c_id][i][0][0] < half[0] and contours[c_id][i][0][1] <= half[1]:  # 左下部分
            dmax[2], M1 = cv_updateCorner(contours[c_id][i][0], B, dmax[2], M1)  # 远离右上角B
        elif contours[c_id][i][0][0] >= half[0] and contours[c_id][i][0][1] < half[1]:  # 右下部分
            dmax[3], M0 = cv_updateCorner(contours[c_id][i][0], A, dmax[3], M0)  # 远离左上角A
        elif contours[c_id][i][0][0] > half[0] and contours[c_id][i][0][1] >= half[1]:  # 右上部分
            dmax[0], M3 = cv_updateCorner(contours[c_id][i][0], D, dmax[0], M3)  # 远离左下角D
        elif contours[c_id][i][0][0] <= half[0] and contours[c_id][i][0][1] > half[1]:  # 左上部分
            dmax[1], M2 = cv_updateCorner(contours[c_id][i][0], C, dmax[1], M2)  # 远离右下角D

    quad = [M0, M1, M2, M3]
    return quad



# 代码 8-21 由QR码的朝向标记定位块顶点的位置
def cv_updateCornerOr(orientation, IN):
    if orientation == 'north':
        M0 = IN[0]
        M1 = IN[1]
        M2 = IN[2]
        M3 = IN[3]
    elif orientation == 'east':
        M0 = IN[1]
        M1 = IN[2]
        M2 = IN[3]
        M3 = IN[0]
    elif orientation == 'south':
        M0 = IN[2]
        M1 = IN[3]
        M2 = IN[0]
        M3 = IN[1]
    elif orientation == 'west':
        M0 = IN[3]
        M1 = IN[0]
        M2 = IN[1]
        M3 = IN[2]

    return [M0, M1, M2, M3]



# 代码 8-22 计算向量叉乘的函数cross
def cross(v1, v2):
    return v1[0] * v2[1] - v1[1] * v2[0]



# 代码 8-23 计算两条直线交点
def getIntersectionPoint(a1, a2, b1, b2):
    r = [a2[0] - a1[0], a2[1] - a1[1]]
    s = [b2[0] - b1[0], b2[1] - b1[1]]

    if cross(r, s) == 0:
        return 0  # 无交点
    else:
        t = cross(b1 - a1, s) / cross(r, s)
    return [a1[0] + t * r[0], a1[1] + t * r[1]]



# 代码 8-24 由直线交点得出右下角
if top < len(contours) and right < len(contours) and bottom < len(contours):
    tempL = cv_getVertices(contours, top, slope)
    tempM = cv_getVertices(contours, right, slope)
    tempO = cv_getVertices(contours, bottom, slope)

    L = cv_updateCornerOr(orientation, tempL)
    M = cv_updateCornerOr(orientation, tempM)
    O = cv_updateCornerOr(orientation, tempO)

    N = getIntersectionPoint(M[1], M[2], O[3], O[2])
    N = [int(N[0]), int(N[1])]

    ding_dian = [L[0], M[1], N, O[3]]
    # 按顺序输出四个角点，ding_dian[0]是左上角，ding_dian[1]是左下角，ding_dian[2]是右下角，ding_dian[3]是右上角
    print(ding_dian)



# 代码 8-25 通过OpenCV透视变换实现QR码校正
import cv2
import numpy as np

img = cv2.imread('../data/Qrcode.jpg').astype(np.uint8)
rows, cols = img.shape[: 2]
k = 600  # 设置窗口大小

# original pts
pts_o = np.float32([ding_dian[0], ding_dian[1], ding_dian[2], ding_dian[3]])
pts_d = np.float32([[0, 0], [0, k], [k, k], [k, 0]])  # 这是变换之后的图上四个点的位置

# get transform matrix
M1 = cv2.getPerspectiveTransform(pts_o, pts_d)
# apply transformation
dst = cv2.warpPerspective(img, M1, (k, k))  # 最后一参数是输出dst的尺寸。可以和原来图片尺寸不一致。按需求来确定
cv2.imshow('dst', dst)
cv2.waitKey(0)
cv2.destroyAllWindows()



# 代码 8-26 Pyzbar库的使用方法
from pyzbar.pyzbar import decode

img = cv2.imread('../data/Qrcode.jpg')
result = decode(img)
print(result[0].data.decode('utf-8'))

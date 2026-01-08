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

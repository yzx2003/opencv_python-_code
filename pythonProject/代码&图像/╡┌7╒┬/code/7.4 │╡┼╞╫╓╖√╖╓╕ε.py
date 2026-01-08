import cv2
import matplotlib.pyplot as plt
import numpy as np

de_horiboxAndverbox_thresh = \
cv2.imread('../tmp/plate_bin.png', cv2.IMREAD_GRAYSCALE)
# 代码7-9 车牌字符分割
_meta_kernel = np.asarray([0, 1, 0])
h_final, w_final = de_horiboxAndverbox_thresh.shape
final_ver_kermel = np.tile(_meta_kernel, (h_final, 1))
final_ver_pixel = list()
de_horiboxAndverbox_thresh_pad = np.pad(de_horiboxAndverbox_thresh, ((0, 0), (1, 1)), 'constant',
                                        constant_values=(0, 0))
for index in range(0, w_final):
    ver_piece = de_horiboxAndverbox_thresh_pad[:, 0 + index: 3 + index] // 255  # 归一化灰度值
    ver_res = (ver_piece * final_ver_kermel).sum() / h_final * 100
    final_ver_pixel.append(ver_res)

final_ver_array = np.arange(0, w_final)
point1_left = w_final * 33 / 416
point1_right = w_final * 85 / 416

point2_left = w_final * 90 / 416
point2_right = w_final * 163 / 416

point3_left = w_final * 170 / 416
point3_right = w_final * 220 / 416

point4_left = w_final * 226 / 416
point4_right = w_final * 278 / 416

point5_left = w_final * 285 / 416
point5_right = w_final * 335 / 416

point6_left = w_final * 345 / 416
point6_right = w_final * 382 / 416

point1_standard_array = final_ver_array[round(point1_left): round(point1_right)]
point2_standard_array = final_ver_array[round(point2_left): round(point2_right)]
point3_standard_array = final_ver_array[round(point3_left): round(point3_right)]
point4_standard_array = final_ver_array[round(point4_left): round(point4_right)]
point5_standard_array = final_ver_array[round(point5_left): round(point5_right)]
point6_standard_array = final_ver_array[round(point6_left): round(point6_right)]
charactor_thresh = 20
final_candidate_index = np.where(np.asarray(final_ver_pixel) < charactor_thresh)[0]

point1_cut_index, point2_cut_index, point3_cut_index = None, None, None
point4_cut_index, point5_cut_index, point6_cut_index = None, None, None

point1_cut_indexs = list(set(final_candidate_index).intersection(point1_standard_array))
point2_cut_indexs = list(set(final_candidate_index).intersection(point2_standard_array))
point3_cut_indexs = list(set(final_candidate_index).intersection(point3_standard_array))
point4_cut_indexs = list(set(final_candidate_index).intersection(point4_standard_array))
point5_cut_indexs = list(set(final_candidate_index).intersection(point5_standard_array))
point6_cut_indexs = list(set(final_candidate_index).intersection(point6_standard_array))


def standard_div(final_ver_pixel, indexs, charactor_thresh=19):
    sum_area = 0
    sum_value = 0
    for _index in indexs:
        value = pow(charactor_thresh - final_ver_pixel[_index], 200)
        area = _index * value
        sum_area += area
        sum_value += value
    div_index = round((sum_area / sum_value))
    return div_index


if len(point1_cut_indexs) > 0:
    point1_cut_index = int(standard_div(final_ver_pixel, point1_cut_indexs))
if len(point2_cut_indexs) > 0:
    point2_cut_index = int(standard_div(final_ver_pixel, point2_cut_indexs))
if len(point3_cut_indexs) > 0:
    point3_cut_index = int(standard_div(final_ver_pixel, point3_cut_indexs))
if len(point4_cut_indexs) > 0:
    point4_cut_index = int(standard_div(final_ver_pixel, point4_cut_indexs))
if len(point5_cut_indexs) > 0:
    point5_cut_index = int(standard_div(final_ver_pixel, point5_cut_indexs))
if len(point6_cut_indexs) > 0:
    point6_cut_index = int(standard_div(final_ver_pixel, point6_cut_indexs))
# 显示车牌字符垂直投影结果图
plt.bar(range(len(final_ver_pixel)), final_ver_pixel, width=1, fc='w')
plt.show()

low_index = None
first_charactor, second_charactor, third_charactor, forth_charactor = None, None, None, None
fifth_charactor, six_charactor, seventh_charactor = None, None, None

if point1_cut_index != None:
    first_charactor = de_horiboxAndverbox_thresh[:, low_index: point1_cut_index]
    low_index = point1_cut_index
if point2_cut_index != None:
    second_charactor = de_horiboxAndverbox_thresh[:, low_index: point2_cut_index]
    low_index = point2_cut_index
if point3_cut_index != None:
    third_charactor = de_horiboxAndverbox_thresh[:, low_index: point3_cut_index]
    low_index = point3_cut_index
if point4_cut_index != None:
    forth_charactor = de_horiboxAndverbox_thresh[:, low_index: point4_cut_index]
    low_index = point4_cut_index
if point5_cut_index != None:
    fifth_charactor = de_horiboxAndverbox_thresh[:, low_index: point5_cut_index]
    low_index = point5_cut_index
if point6_cut_index != None:
    sixth_charactor = de_horiboxAndverbox_thresh[:, low_index: point6_cut_index]
    seventh_charactor = de_horiboxAndverbox_thresh[:, point6_cut_index:]

# 显示车牌字符分割
plt.subplot(241)
plt.imshow(first_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(242)
plt.imshow(second_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(243)
plt.imshow(third_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(244)
plt.imshow(forth_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(245)
plt.imshow(fifth_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(246)
plt.imshow(sixth_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.subplot(247)
plt.imshow(seventh_charactor, cmap=plt.cm.gray)
plt.yticks([])
plt.xticks([])
plt.show()

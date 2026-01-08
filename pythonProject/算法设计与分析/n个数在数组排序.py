#设计一个算法对n个实数组成的数组进行重新排序，使得其中所有负元素都位于正元素之前。这个算法要兼顾空间效率和时间效率。


def rearrange_array(arr):
    left, right = 0, len(arr) - 1

    while left <= right:
        if arr[left] < 0 and arr[right] >= 0:
            # 交换左右指针所指元素的位置
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
        elif arr[left] >= 0:
            # 左指针指向正数，向右移动
            left += 1
        elif arr[right] < 0:
            # 右指针指向负数，向左移动
            right -= 1

    return arr


# 测试算法
arr = [1, -3, 5, -7, 9, -2, -4, 6]
rearranged_arr = rearrange_array(arr)
print("Rearranged array:", rearranged_arr)

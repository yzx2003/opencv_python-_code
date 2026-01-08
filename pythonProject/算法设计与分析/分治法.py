import time

def matrix_multiply_recursive(A, B):
    n = len(A)

    if n == 1:
        return [[A[0][0] * B[0][0]]]

    # 初始化结果矩阵C
    C = [[0 for _ in range(n)] for _ in range(n)]

    # 划分子矩阵
    half = n // 2
    A11 = [row[:half] for row in A[:half]]
    A12 = [row[half:] for row in A[:half]]
    A21 = [row[:half] for row in A[half:]]
    A22 = [row[half:] for row in A[half:]]

    B11 = [row[:half] for row in B[:half]]
    B12 = [row[half:] for row in B[:half]]
    B21 = [row[:half] for row in B[half:]]
    B22 = [row[half:] for row in B[half:]]

    # 递归计算子矩阵的乘积
    C11 = matrix_add(matrix_multiply_recursive(A11, B11), matrix_multiply_recursive(A12, B21))
    C12 = matrix_add(matrix_multiply_recursive(A11, B12), matrix_multiply_recursive(A12, B22))
    C21 = matrix_add(matrix_multiply_recursive(A21, B11), matrix_multiply_recursive(A22, B21))
    C22 = matrix_add(matrix_multiply_recursive(A21, B12), matrix_multiply_recursive(A22, B22))

    # 合并子矩阵
    for i in range(half):
        for j in range(half):
            C[i][j] = C11[i][j]
            C[i][j + half] = C12[i][j]
            C[i + half][j] = C21[i][j]
            C[i + half][j + half] = C22[i][j]

    return C

def matrix_add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

A = [[1, 0, 2, 1], [4, 1, 1, 0], [0, 1, 3, 0], [5, 0, 2, 1]]
B = [[0, 1, 0, 1], [2, 1, 0, 4], [2, 0, 1, 1], [1, 3, 5, 0]]

# 计算运行时间
start_time = time.time()
C = matrix_multiply_recursive(A, B)
end_time = time.time()

print("Result of matrix multiplication using ordinary divide and conquer algorithm:")
for row in C:
    print(row)

print("Time taken:", end_time - start_time, "seconds")

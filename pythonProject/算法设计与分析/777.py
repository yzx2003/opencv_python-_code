#投资分配问题
def max_investment_profit(investments, max_amount):
    n = len(investments)
    dp = [[0] * (max_amount + 1) for _ in range(n + 1)]

    # 动态规划填表
    for i in range(1, n + 1):
        for j in range(1, max_amount + 1):
            dp[i][j] = dp[i - 1][j]  # 不投资当前项目的情况
            for k in range(1, min(j, len(investments[i - 1])) + 1):
                dp[i][j] = max(dp[i][j], dp[i - 1][j - k] + investments[i - 1][k - 1])

    # 回溯找到具体的投资组合
    result = []
    remaining_amount = max_amount
    for i in range(n, 0, -1):
        if dp[i][remaining_amount] != dp[i - 1][remaining_amount]:
            for k in range(1, min(remaining_amount, len(investments[i - 1])) + 1):
                if dp[i][remaining_amount] == dp[i - 1][remaining_amount - k] + investments[i - 1][k - 1]:
                    result.append((i, k))
                    remaining_amount -= k
                    break

    result.reverse()
    return dp[n][max_amount], result

# 投资效益表（千元）
investments = [
    [2, 3, 5, 6, 10, 15],
    [1, 4, 6, 7, 10, 13],
    [3, 4, 7, 8, 11, 16],
    [2, 3, 8, 9, 12, 14]
]

max_amount = 6

max_profit, investment_plan = max_investment_profit(investments, max_amount)

print(f"最大总效益: {max_profit} 千元")
print("投资方案:")
for project, amount in investment_plan:
    print(f"项目 {project}, 投资 {amount} 万元")


#0-1背包问题
def knapsack(weights, values, capacity):
    n = len(weights)
    # 初始化 dp 数组
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # 填充 dp 数组
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])
            else:
                dp[i][w] = dp[i - 1][w]

    # 回溯找到具体的装入物品
    w = capacity
    items_included = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            items_included.append(i)
            w -= weights[i - 1]

    items_included.reverse()
    return dp[n][capacity], items_included

# 物品的重量和价值
weights = [1, 2, 3, 4]
values = [2, 4, 4, 5]
capacity = 5

max_value, items_included = knapsack(weights, values, capacity)

print(f"最大总价值: {max_value}")
print("装入背包的物品编号:")
for item in items_included:
    print(f"物品 {item}")

#矩阵连乘问题
def matrix_chain_order(p):
    n = len(p) - 1  # 矩阵的数量
    dp = [[0] * n for _ in range(n)]  # 初始化 dp 数组

    # l 是链的长度
    for l in range(2, n + 1):
        for i in range(n - l + 1):
            j = i + l - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                q = dp[i][k] + dp[k + 1][j] + p[i] * p[k + 1] * p[j + 1]
                if q < dp[i][j]:
                    dp[i][j] = q

    return dp[0][n - 1]


# 矩阵维度数组
p = [3, 20, 5, 10, 100, 8]

# 计算最少乘法次数
min_operations = matrix_chain_order(p)

print(f"最少乘法次数: {min_operations}")
